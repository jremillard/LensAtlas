"""US10955647B2/embodiment-6: zoom lens, 28 elements, 8.2 to 820 mm, f/1.8 to 4.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d10, d17, d22, d27
    1: (8.2, 1.8, 33.85, 3.49, 305.18, 4.47, 2.96),
    2: (25.93, 1.8, 11.98, 91.43, 181.01, 28.13, 15.53),
    3: (100.0, 1.8, 3.15, 162.49, 106.0, 7.46, 40.15),
    4: (340.0, 1.8, 0.93, 189.91, 54.67, 5.83, 65.69),
    5: (820.0, 4.3, 0.38, 198.89, 8.0, 14.07, 95.14),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    11: (0.0, 1.83609e-06, 0.0, -6.30361e-10, 0.0, 7.63784e-13, 0.0, -3.16575e-15, 0.0, 7.59157e-18, 0.0, -8.97741e-21, 0.0, 4.31396e-24),
    19: (0.0, 2.64274e-07, 0.0, 7.55668e-12, 0.0, -5.87841e-14, 0.0, 8.61821e-17, 0.0, -6.64826e-20, 0.0, 2.64407e-23, 0.0, -4.26116e-27),
    26: (0.0, -2.26585e-07, 0.0, 2.05948e-12, 0.0, -2.29236e-13, 0.0, 6.05997e-16, 0.0, -1.55559e-18, 5.62796e-20, -6.46245e-22, -1.84042e-24, 6.11257e-26),
}  # fmt: skip


def rows(d10, d17, d22, d27):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2550.574, 5.5, (1.834, 37.2)),  # 1
        (358.822, 2.0, None),
        (360.578, 25.13, (1.43387, 95.1)),
        (-698.943, 26.64, None),
        (362.553, 18.28, (1.43387, 95.1)),  # 5
        (-2879.955, 0.11, None),
        (255.75, 18.62, (1.43387, 95.1)),
        (1545.538, 1.5, None),
        (187.634, 14.84, (1.43875, 94.7)),
        (376.362, d10, None),  # 10
        (-477.702, 2.2, (2.0033, 28.3)),
        (35.584, 13.01, None),
        (-40.423, 1.45, (1.74951, 35.3)),
        (68.714, 10.75, (1.92286, 18.9)),
        (-46.34, 1.37, None),  # 15
        (-39.496, 2.0, (1.9165, 31.6)),
        (-82.618, d17, None),
        (120.906, 15.7, (1.72916, 54.7)),
        (-160.885, 9.75, None),
        (89.745, 10.47, (1.497, 81.5)),  # 20
        (558.194, 2.6, (2.0033, 28.3)),
        (88.968, d22, None),
        (99.262, 13.16, (1.43875, 94.7)),
        (-153.613, 2.5, (1.85478, 24.8)),
        (-254.493, 0.19, None),  # 25
        (3077.637, 6.12, (1.60311, 60.6)),
        (-180.143, d27, None),
        (0.0, 5.23, None),  # 28: stop
        (-97.64, 1.4, (1.83481, 42.7)),
        (56.154, 0.5, None),  # 30
        (33.774, 4.31, (1.8081, 22.8)),
        (201.71, 3.59, None),
        (-60.627, 1.4, (1.883, 40.8)),
        (-362.32, 4.66, None),
        (104.766, 1.5, (1.83481, 42.7)),  # 35
        (28.532, 3.6, (1.72825, 28.5)),
        (57.274, 4.85, None),
        (-44.51, 1.5, (1.9165, 31.6)),
        (103.238, 7.66, (1.51742, 52.4)),
        (-24.689, 16.0, None),  # 40
        (96.227, 6.13, (1.6398, 34.5)),
        (-45.494, 1.7, None),
        (-62.145, 1.5, (1.883, 40.8)),
        (45.533, 8.55, (1.43875, 94.7)),
        (-88.057, 0.2, None),  # 45
        (49.743, 7.25, (1.51633, 64.1)),
        (-42.988, 1.5, (1.9165, 31.6)),
        (-135.755, 0.2, None),
        (66.978, 4.58, (1.58144, 40.8)),
        (-168.876, 5.0, None),  # 50
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 13.3, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
