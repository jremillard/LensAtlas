"""US10955647B2/embodiment-1: zoom lens, 29 elements, 8.5 to 1020 mm, f/1.75 to 5.25. RayOptics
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
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d12, d19, d25, d30
    1: (8.5, 1.75, 32.91, 3.47, 289.33, 4.21, 2.99),
    2: (28.13, 1.75, 11.06, 94.7, 168.2, 21.63, 15.46),
    3: (100.0, 1.75, 3.15, 154.53, 96.92, 10.3, 38.24),
    4: (340.0, 1.75, 0.93, 185.25, 55.51, 4.08, 55.16),
    5: (1020.0, 5.25, 0.31, 194.08, 2.0, 4.5, 99.42),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    13: (1.99852, 2.74335e-07, 1.15677e-06, 9.95673e-08, -2.75064e-08, 4.02226e-09, -3.06848e-10, 6.12079e-12, 9.10515e-13, -8.52506e-14, 3.28486e-15, -6.85632e-17, 1.35261e-18, -3.84859e-20, 5.544e-22),
    21: (12.1093, -2.90901e-08, 2.82183e-07, 1.58196e-09, -5.59441e-11, 1.1062e-12, -2.00796e-14, -1.5073e-15, 9.78964e-17, 5.86871e-20, -6.30815e-20, 1.04584e-22, 1.70834e-23, 1.44467e-25, -4.73901e-27),
    30: (-223.4, 1.70768e-07, 2.77687e-07, -5.73181e-09, 4.69555e-10, -1.3623e-11, 1.39733e-13, 7.92918e-15, -2.98156e-16, -8.14405e-18, 4.58582e-19, 2.06016e-21, -2.25443e-22, -8.57551e-25, 5.80568e-26),
}  # fmt: skip


def rows(d12, d19, d25, d30):
    """Surfaces 1 to 56: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-2942.188, 6.0, (1.83481, 42.7)),  # 1
        (335.459, 1.8, None),
        (335.066, 23.71, (1.43387, 95.1)),
        (-1057.929, 0.2, None),
        (525.299, 14.68, (1.43387, 95.1)),  # 5
        (-2449.905, 25.25, None),
        (377.042, 20.53, (1.43387, 95.1)),
        (-1365.497, 0.25, None),
        (306.954, 16.16, (1.43387, 95.1)),
        (1716.232, 1.5, None),  # 10
        (188.244, 16.19, (1.43875, 94.7)),
        (408.078, d12, None),
        (-532.824, 2.2, (2.0033, 28.3)),
        (38.132, 11.72, None),
        (-44.546, 1.45, (1.7432, 49.3)),  # 15
        (72.565, 9.77, (1.89286, 20.4)),
        (-46.484, 1.63, None),
        (-41.758, 2.0, (1.883, 40.8)),
        (-152.608, d19, None),
        (152.336, 11.49, (1.72916, 54.7)),  # 20
        (-265.715, 6.62, None),
        (139.888, 13.5, (1.43875, 94.7)),
        (-246.304, 0.5, None),
        (264.094, 2.6, (1.85478, 24.8)),
        (97.106, d25, None),  # 25
        (86.506, 15.39, (1.497, 81.5)),
        (-236.969, 0.5, None),
        (415.877, 2.5, (1.80518, 25.4)),
        (139.362, 7.85, (1.60311, 60.6)),
        (-764.201, d30, None),  # 30
        (0.0, 5.46, None),  # 31: stop
        (-100.588, 1.4, (1.883, 40.8)),
        (50.285, 1.36, None),
        (40.817, 3.6, (1.92286, 18.9)),
        (96.042, 4.19, None),  # 35
        (-79.866, 1.7, (1.804, 46.5)),
        (-114.439, 7.69, None),
        (447.233, 1.5, (1.804, 46.5)),
        (36.261, 4.29, (1.84666, 23.9)),
        (154.673, 4.71, None),  # 40
        (-40.896, 1.5, (1.8919, 37.1)),
        (100.531, 8.12, (1.51633, 64.1)),
        (-29.819, 12.96, None),
        (95.109, 5.83, (1.51742, 52.4)),
        (-65.823, 1.4, None),  # 45
        (-142.7, 1.5, (1.883, 40.8)),
        (37.951, 7.64, (1.48749, 70.2)),
        (-86.098, 0.2, None),
        (111.798, 7.63, (1.51742, 52.4)),
        (-35.378, 1.5, (1.883, 40.8)),  # 50
        (-107.947, 0.2, None),
        (90.094, 7.67, (1.53996, 59.5)),
        (-53.741, 10.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),  # 55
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
