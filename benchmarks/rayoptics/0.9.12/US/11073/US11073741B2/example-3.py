"""US11073741B2/example-3: zoom lens, 16 elements, 14.42 to 29.1 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d13, d14, d17, d21, d30
    1: (14.42, 2.92, 56.32, 29.25, 6.6, 14.27, 1.6, 5.32, 14.2),
    2: (23.0, 2.92, 43.25, 8.2, 13.49, 4.99, 10.89, -0.15, 21.84),
    3: (29.1, 2.92, 36.63, 2.2, 10.4, 2.88, 13.0, -0.83, 29.07),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 9.12334e-06, -1.4206e-08, 4.34729e-11, -8.74169e-14, 1.02679e-16, -6.43096e-20, 1.68912e-23),
    2: (-0.893367, 3.79524e-08, -5.07064e-09, -1.14893e-10, 9.36196e-13, -2.65811e-15, 2.2787e-18, 0.0),
    3: (0.0, -1.02888e-05, -1.38723e-07, 1.18981e-09, -3.41414e-12, 3.80422e-15, 2.89821e-19, -2.70649e-21),
    4: (0.0, 4.72216e-06, -1.41758e-07, 1.6534e-09, -6.55785e-12, 1.51299e-14, -1.52426e-17, 0.0),
    27: (0.0, -7.04435e-05, 2.07231e-07, -9.97067e-10, 4.95238e-12, -1.12135e-14, 9.39583e-18, -2.05544e-20),
    28: (0.0, -5.05135e-05, 2.12633e-07, -6.02723e-10, 2.05246e-12, -3.41573e-15, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d14, d17, d21, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (3000.0, 2.85, (1.58313, 59.4)),  # 1
        (17.203, 12.67, None),
        (5528.803, 2.25, (1.854, 40.4)),
        (71.932, 6.04, None),
        (-56.21, 1.2, (1.59522, 67.7)),  # 5
        (63.894, 0.15, None),
        (44.388, 6.72, (1.85478, 24.8)),
        (-318.556, d8, None),
        (63.59, 2.21, (1.80518, 25.4)),
        (314.826, 0.15, None),  # 10
        (45.943, 1.0, (1.89286, 20.4)),
        (23.359, 5.0, (1.54072, 47.2)),
        (-455.41, d13, None),
        (0.0, d14, None),  # 14: stop
        (29.639, 1.2, (2.00069, 25.5)),  # 15
        (20.319, 7.62, (1.53775, 74.7)),
        (-81.736, d17, None),
        (-64.883, 4.17, (1.95906, 17.5)),
        (-23.06, 0.75, (1.85026, 32.3)),
        (180.484, 3.27, None),  # 20
        (0.0, d21, None),
        (32.881, 9.68, (1.497, 81.6)),
        (-43.472, 0.15, None),
        (45.776, 8.66, (1.497, 81.6)),
        (-32.604, 1.2, (2.0509, 26.9)),  # 25
        (152.153, 4.38, None),
        (-82.58, 2.1, (1.854, 40.4)),
        (-1000.0, 0.15, None),
        (137.445, 2.72, (1.92286, 20.9)),
        (-877.955, d30, None),  # 30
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
