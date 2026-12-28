"""US10955647B2/embodiment-3: zoom lens, 28 elements, 8.4 to 924 mm, f/1.7 to 4.62. RayOptics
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
STOP = 33

POSITIONS = {  # focal length, F-number, half field, d14, d21, d27, d32
    1: (8.4, 1.7, 33.22, 4.24, 286.32, 9.46, 3.0),
    2: (27.2, 1.7, 11.43, 93.54, 162.28, 30.22, 16.97),
    3: (100.0, 1.7, 3.15, 159.76, 95.64, 10.08, 37.55),
    4: (340.0, 1.7, 0.93, 190.32, 54.37, 6.04, 52.28),
    5: (924.0, 4.62, 0.34, 198.19, 2.0, 11.39, 91.43),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    15: (0.0, 2.1305e-06, -1.07468e-09, 3.52332e-12, -1.62648e-14, 4.413e-17, -6.12921e-20, 3.38323e-23),
    23: (0.0, 2.65731e-07, 8.73889e-13, 9.53629e-16, 1.79718e-18, -6.22792e-22, 0.0, 0.0),
    28: (0.0, -1.43773e-07, -4.20671e-12, -7.49249e-15, 6.99021e-18, -1.75185e-21, 0.0, 0.0),
}  # fmt: skip


def rows(d14, d21, d27, d32):
    """Surfaces 1 to 56: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-3617.003, 6.0, (1.7725, 49.6)),  # 1
        (378.684, 2.23, None),
        (405.889, 22.86, (1.43387, 95.1)),
        (-1282.316, 0.2, None),
        (1317.93, 6.0, (1.834, 37.2)),  # 5
        (558.265, 1.5, None),
        (429.895, 23.76, (1.43387, 95.1)),
        (-827.583, 25.35, None),
        (409.548, 21.66, (1.43387, 95.1)),
        (-1037.829, 0.25, None),  # 10
        (259.781, 19.02, (1.43387, 95.1)),
        (1228.124, 1.5, None),
        (185.727, 15.44, (1.43875, 94.7)),
        (350.267, d14, None),
        (-172.526, 2.2, (1.95375, 32.3)),  # 15
        (42.749, 10.1, None),
        (-52.46, 1.45, (1.816, 46.6)),
        (55.395, 12.02, (1.8081, 22.8)),
        (-37.896, 0.8, None),
        (-35.733, 1.8, (1.883, 40.8)),  # 20
        (-113.585, d21, None),
        (138.92, 11.86, (1.60311, 60.6)),
        (-241.742, 0.5, None),
        (281.206, 11.66, (1.53775, 74.7)),
        (-152.264, 0.2, None),  # 25
        (-394.24, 2.7, (1.9165, 31.6)),
        (239.547, d27, None),
        (156.554, 10.38, (1.6968, 55.5)),
        (-286.5, 0.2, None),
        (132.269, 2.7, (1.85478, 24.8)),  # 30
        (72.022, 14.34, (1.497, 81.5)),
        (-387.487, d32, None),
        (0.0, 5.31, None),  # 33: stop
        (-129.921, 1.4, (1.816, 46.6)),
        (49.359, 1.16, None),  # 35
        (39.074, 6.11, (1.8081, 22.8)),
        (-474.832, 4.1, None),
        (-62.431, 1.4, (1.883, 40.8)),
        (289.603, 8.8, None),
        (-865.664, 1.5, (1.72916, 54.7)),  # 40
        (65.387, 4.28, None),
        (195.085, 3.25, (1.6398, 34.5)),
        (-1211.1, 5.64, None),
        (-178.966, 6.09, (1.54814, 45.8)),
        (-37.844, 1.7, None),  # 45
        (-156.436, 1.5, (1.883, 40.8)),
        (37.026, 9.28, (1.48749, 70.2)),
        (-56.506, 0.2, None),
        (186.143, 7.58, (1.497, 81.5)),
        (-33.563, 1.5, (1.91082, 35.3)),  # 50
        (-82.365, 0.2, None),
        (87.446, 7.84, (1.51742, 52.4)),
        (-47.375, 10.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),  # 55
        (0.0, 13.27, None),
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
