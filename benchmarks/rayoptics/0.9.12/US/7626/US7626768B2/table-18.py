"""Zoom lens, 7 elements, 7.06 to 20.1 mm, f/1.96 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.35  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (13.77, 7.59, 0.79, 0.495494),
    2: (6.15, 8.07, 4.28, 0.487629),
    3: (1.15, 12.02, 6.5, 0.486989),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000478485, -2.71492e-05, 8.50633e-07, -1.21986e-08, 7.2001e-11),
    2: (0.0, 0.000248666, -2.59409e-05, -1.25078e-07, 2.89371e-08, -5.65562e-10),
    7: (0.0, -0.000398997, -8.90933e-07, -2.60573e-08, -9.58774e-10, 0.0),
    8: (0.0, 0.000476749, -2.35319e-06, 5.30018e-08, 0.0, 0.0),
    13: (0.0, 0.000122023, -3.67055e-05, 5.84669e-06, -3.87348e-07, 9.48144e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (16.729, 0.72, 1.81474),  # 1
        (6.464, 3.52, None),
        (11.169, 1.67, 1.84666),
        (42.179, 1.39, None),
        (-11.183, 0.6, 1.713),  # 5
        (-218.787, d6, None),
        (6.828, 2.63, 1.56907),
        (-17.616, 1.0, None),
        (10.138, 0.67, 1.92286),
        (5.946, 2.28, None),  # 10
        (-32.449, 1.37, 1.5168),
        (-8.425, d12, None),
        (-12.285, 0.8, 1.5247),
        (-23.623, d14, None),
        (0.0, 0.64, 1.54892),  # 15
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),
        (0.0, d18, None),  # 18
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
