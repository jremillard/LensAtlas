"""US8873145B2/embodiment-4: zoom lens, 8 elements, 14.49 to 40.529 mm, f/3.64 to 5.82. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14, d16
    1: (14.4899, 3.64031, 40.4773, 18.874, 2.7324, 4.692, 14.198085),
    2: (24.2335, 5.30492, None, 7.4771, 8.3624, 5.6216, 14.197556),
    3: (40.5295, 5.82497, None, 0.6582, 17.4448, 7.1489, 14.195905),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.57427e-05, -1.32744e-07, 0.0, 0.0),
    2: (0.0, -6.15065e-05, 2.24315e-07, 0.0, 0.0),
    3: (0.0, -1.29488e-04, 5.28895e-08, 3.07124e-09, 1.95031e-11),
    4: (0.0, -1.30285e-04, -5.4878e-08, 0.0, 0.0),
    5: (0.0, -1.34224e-04, 1.50304e-07, 0.0, 0.0),
    6: (0.0, -3.11109e-05, 6.81604e-07, 8.18975e-09, -1.32095e-10),
    11: (0.0, 6.85977e-05, 2.88568e-06, 0.0, 0.0),
    12: (0.0, 1.52226e-04, 2.52703e-06, -4.0491e-08, -3.74572e-09),
    13: (0.0, 1.78019e-05, -1.0232e-06, 0.0, 0.0),
    14: (0.0, 3.38629e-05, -1.03637e-06, 0.0, 0.0),
    15: (0.0, -3.09714e-05, 4.70375e-07, -2.34372e-09, 6.26523e-12),
    16: (0.0, -2.82431e-05, 2.5379e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1000.0, 0.9, (1.80139, 45.4)),  # 1
        (9.9965, 3.6058, None),
        (17.0719, 1.6622, (2.0196, 21.5)),
        (28.7649, d4, None),
        (17.2335, 1.9494, (1.694, 56.3)),  # 5
        (-35.3104, 1.0552, None),
        (0.0, 3.1277, None),  # 7: stop
        (15.3201, 0.4, (1.8061, 33.3)),
        (6.7145, 3.0951, (1.497, 81.6)),
        (-12.0311, 0.5, None),  # 10
        (-54.882, 0.4, (1.54, 56)),
        (13.2688, d12, None),
        (-41.8457, 0.6, (1.854, 40.4)),
        (27.7295, d14, None),
        (48.9066, 3.6211, (1.88202, 37.2)),  # 15
        (-36.5074, d16, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
