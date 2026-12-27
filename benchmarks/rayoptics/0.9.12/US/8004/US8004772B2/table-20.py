"""US8004772B2/table-20: zoom lens, 8 elements, 4.593 to 24.602 mm, f/2.91 to 6.92. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (4.5928, 2.90896, 43.5348, 13.7226, 2.252, 3.9365, 0.404823),
    2: (10.295, 4.74737, None, 4.3, 9.2104, 3.5152, 0.361425),
    3: (24.6021, 6.91879, None, 0.2, 24.8417, 0.9346, 0.373689),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.5274e-06, 1.34755e-06, -2.37945e-08, 6.53313e-12, 0.0, 0.0),
    2: (-1.51232, 9.13792e-04, 1.00193e-05, -3.69775e-06, 2.88686e-07, -9.37576e-09, 1.08259e-10),
    3: (0.0, 1.27176e-04, 7.89593e-06, -2.36128e-06, 1.72237e-07, -5.38467e-09, 6.18081e-11),
    5: (0.0, -7.0696e-04, -3.25988e-07, -9.87767e-06, 2.42687e-06, -3.19796e-07, 1.7021e-08),
    14: (0.0, 3.70421e-04, -5.43849e-05, 1.64888e-06, 1.80901e-09, -5.31193e-09, 0.0),
    15: (0.0, 5.24695e-04, -4.63237e-05, 1.20665e-06, 4.10694e-09, -4.23522e-09, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (133.912, 1.06, (1.85976, 40.6)),  # 1
        (5.429, 1.732, None),
        (9.156, 1.98, (1.99537, 20.7)),
        (17.36, d4, None),
        (4.974, 1.55, (1.80434, 40.8)),  # 5
        (117.925, 0.15, None),
        (13.339, 1.05, (1.72916, 54.7)),
        (-20.65, 0.01, (1.56732, 42.8)),
        (-20.65, 0.4, (1.76182, 26.6)),
        (3.748, 0.583, None),  # 10
        (17.95, 1.03, (1.6968, 55.5)),
        (-25.802, 0.4, None),
        (0.0, d13, None),  # 13: stop
        (-116.084, 1.407, (1.68863, 52.8)),
        (-12.283, d15, None),  # 15
        (0.0, 0.28, (1.5168, 64.2)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d19, None),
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
