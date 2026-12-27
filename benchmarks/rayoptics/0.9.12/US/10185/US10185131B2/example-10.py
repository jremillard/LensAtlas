"""US10185131B2/example-10: zoom lens, 9 elements, 14.23 to 40.81 mm, f/3.63 to 5.78. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (14.23, 3.63, 41.495, 20.56, 8.92, 2.0),
    2: (24.17, 4.6, None, 8.4, 9.46, 7.0),
    3: (40.81, 5.78, None, 2.0, 9.11, 17.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.59276e-05, 1.99652e-07, -8.25523e-11, 0.0),
    4: (0.0, 4.04778e-07, 2.43332e-07, 0.0, 0.0),
    7: (0.0, -2.55059e-05, 8.52278e-08, 0.0, 0.0),
    8: (0.0, 9.22418e-05, 8.19004e-07, 0.0, 0.0),
    13: (0.0, -1.18119e-05, 2.82565e-06, -2.01219e-07, 9.46323e-09),
    17: (0.0, -3.6629e-06, 2.52548e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (88.057, 0.9, (1.94595, 17.98)),  # 1
        (18.425, 5.03, None),
        (-91.203, 0.9, (1.8061, 40.92)),
        (23.802, 0.73, None),
        (21.263, 4.36, (1.94595, 17.98)),  # 5
        (453.435, d6, None),
        (9.075, 4.0, (1.497, 81.61)),
        (30.835, 0.5, None),
        (17.493, 2.81, (1.497, 81.61)),
        (-39.971, 1.5, (2.00069, 25.46)),  # 10
        (-110.808, 2.21, None),
        (0.0, 1.11, None),  # 12: stop
        (202.05, 2.57, (1.58313, 59.38)),
        (-5.693, 0.9, (1.8061, 40.92)),
        (-28.174, d15, None),  # 15
        (-8.2, 0.9, (1.497, 81.61)),
        (-27.873, d17, None),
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
