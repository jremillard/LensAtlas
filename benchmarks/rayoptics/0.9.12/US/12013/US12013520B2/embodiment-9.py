"""US12013520B2/embodiment-9: zoom lens, 25 elements, 5.1 to 100 mm, f/1.8 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d15, d17, d19, d26, d29
    1: (5.1, 1.8, 47.15, 1.0, 0.8, 11.44, 43.71, 10.55),
    2: (25.0, 1.8, 12.41, 33.7, 6.31, 5.76, 6.01, 15.72),
    3: (100.0, 3.0, 3.15, 49.13, 3.07, 7.03, 6.8, 1.47),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.98597, 6.95698e-07, 3.52367e-10, -8.66127e-13, 7.16222e-16, -2.38858e-19, 8.68177e-24, 6.98705e-27),
    8: (1.99991, 1.03732e-06, 3.19455e-11, -2.01815e-13, 3.41861e-16, -6.20324e-19, 5.09044e-22, -1.51973e-25),
    18: (1.99997, 1.63347e-05, -1.89426e-07, 4.35196e-09, -5.29639e-11, 2.78594e-13, -2.64644e-16, -1.55724e-18),
    31: (-1.60351, -2.38072e-06, 9.65532e-10, -1.07429e-12, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d17, d19, d26, d29):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (221.313, 2.7, (1.801, 35)),  # 1
        (39.754, 24.98, None),
        (-108.475, 2.1, (1.83481, 42.7)),
        (427.3, 0.14, None),
        (91.778, 4.66, (1.89286, 20.4)),  # 5
        (171.935, 1.62, None),
        (119.733, 11.52, (1.497, 81.5)),
        (-126.235, 6.43, None),
        (112.031, 2.0, (1.7888, 28.4)),
        (50.07, 16.78, (1.43875, 94.7)),  # 10
        (-185.057, 0.29, None),
        (367.718, 9.36, (1.43387, 95.1)),
        (-89.051, 0.28, None),
        (74.594, 9.27, (1.76385, 48.5)),
        (-1385.481, d15, None),  # 15
        (2016.388, 2.0, (1.59522, 67.7)),
        (252.665, d17, None),
        (173.152, 0.95, (2.00069, 25.5)),
        (15.352, d19, None),
        (-45.642, 0.9, (1.8919, 37.1)),  # 20
        (94.649, 0.3, None),
        (143.74, 6.97, (1.8081, 22.8)),
        (-11.485, 0.7, (1.8919, 37.1)),
        (241.662, 0.3, None),
        (50.771, 3.73, (1.6727, 32.1)),  # 25
        (-56.089, d26, None),
        (-32.399, 0.8, (1.7725, 49.6)),
        (72.677, 2.46, (1.85896, 22.7)),
        (-351.427, d29, None),
        (0.0, 1.0, None),  # 30: stop
        (105.6, 7.12, (1.7725, 49.6)),
        (-43.309, 0.2, None),
        (38.75, 8.6, (1.58144, 40.8)),
        (-51.182, 1.0, (1.95375, 32.3)),
        (74.475, 36.76, None),  # 35
        (-143.471, 3.18, (1.72825, 28.5)),
        (-43.34, 0.72, None),
        (101.622, 0.9, (1.883, 40.8)),
        (20.211, 6.72, (1.51823, 58.9)),
        (259.643, 0.19, None),  # 40
        (31.628, 8.31, (1.43875, 94.7)),
        (-32.043, 0.9, (2.001, 29.1)),
        (-388.264, 0.19, None),
        (54.199, 6.38, (1.48749, 70.2)),
        (-38.068, 4.0, None),  # 45
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, 7.41, None),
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
