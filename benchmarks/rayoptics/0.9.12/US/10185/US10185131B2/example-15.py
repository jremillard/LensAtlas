"""US10185131B2/example-15: zoom lens, 9 elements, 10.4 to 19.97 mm, f/3.63 to 5.78. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (10.4, 3.63, 51.28, 15.97, 6.1, 5.0),
    2: (14.41, 4.6, None, 8.78, 6.11, 7.98),
    3: (19.97, 5.78, None, 4.11, 5.57, 13.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.44621e-06, -1.89593e-07, 1.96871e-09, 0.0),
    4: (0.0, -4.39405e-05, -6.05933e-07, 0.0, 0.0),
    8: (0.0, -5.08335e-05, 4.14805e-07, 0.0, 0.0),
    9: (0.0, 1.45376e-04, 8.8636e-07, 0.0, 0.0),
    13: (0.0, -1.78063e-04, -6.27491e-06, 1.47009e-07, -1.15453e-08),
    17: (0.0, 1.3508e-04, -1.07155e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.611, 0.5, (1.94595, 17.98)),  # 1
        (11.574, 4.83, None),
        (189.552, 0.5, (1.8061, 40.92)),
        (10.901, 1.82, None),
        (14.723, 4.0, (1.94595, 17.98)),  # 5
        (71.447, d6, None),
        (0.0, 1.2, None),  # 7: stop
        (7.944, 2.35, (1.497, 81.61)),
        (117.82, 2.18, None),
        (12.682, 1.8, (1.497, 81.61)),  # 10
        (55.197, 0.5, (2.00069, 25.46)),
        (13.136, 1.0, None),
        (24.004, 3.14, (1.58313, 59.38)),
        (-7.794, 0.5, (1.8061, 40.92)),
        (-14.875, d15, None),  # 15
        (-8.2, 0.5, (1.497, 81.61)),
        (-28.497, d17, None),
        (0.0, 2.6, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
