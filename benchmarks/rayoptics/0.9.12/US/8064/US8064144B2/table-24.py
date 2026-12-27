"""US8064144B2/table-24: zoom lens, 12 elements, 4.73 to 105.202 mm, f/2.94 to 5.23. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.73, 2.93911, 39.1735, 0.6545, 28.6039, 6.5672, 5.6364, 0.37011),
    2: (32.3327, 3.38403, None, 25.5975, 3.0484, 6.0613, 12.0401, 0.370018),
    3: (105.2017, 5.23447, None, 32.6534, 1.3091, 26.5797, 0.6665, 0.368987),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-6.51516, 1.83172e-04, -2.80928e-06, 3.42057e-08, 9.87349e-10, -3.74201e-11),
    9: (19.6222, 1.46869e-04, -5.98441e-06, 1.36308e-07, -3.03194e-09, -4.21254e-12),
    16: (0.0, -3.48709e-04, -1.57547e-06, -9.11687e-07, 4.51561e-08, 0.0),
    19: (0.0, -7.49537e-06, 1.22932e-06, -1.00174e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.32568, 1.3, (1.84666, 23.8)),  # 1
        (31.96732, 6.0, (1.497, 81.6)),
        (-465.9576, 0.15, None),
        (31.02235, 3.2, (1.60311, 60.7)),
        (70.6161, d5, None),  # 5
        (101.5309, 0.7, (1.90366, 31.3)),
        (7.8689, 4.7, None),
        (-20.55497, 0.8, (1.66547, 55.2)),
        (31.47034, 0.85, None),
        (20.42499, 2.45, (1.92286, 20.9)),  # 10
        (-33.42648, 0.6, (1.83481, 42.7)),
        (140.4163, d12, None),
        (0.0, 2.3, None),  # 13: stop
        (8.34831, 1.9, (1.6968, 55.5)),
        (53.23219, 2.25, None),  # 15
        (10.0129, 1.58, (1.66547, 55.2)),
        (-22.10466, 0.5, (1.71736, 29.5)),
        (6.46268, d18, None),
        (13.27992, 3.8, (1.60602, 57.4)),
        (-10.79685, 0.6, (1.68893, 31.2)),  # 20
        (-52.08229, d21, None),
        (0.0, 1.5, (1.51633, 64)),
        (0.0, d23, None),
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
