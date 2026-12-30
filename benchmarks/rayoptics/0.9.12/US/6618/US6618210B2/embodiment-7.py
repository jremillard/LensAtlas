"""Zoom lens, 8 elements, 4.44 to 13.25 mm, f/2.8 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d6, d15, d17
    1: (1e10, 14.48223, 1.09133, 1.22483),
    2: (1e10, 5.03859, 3.60873, 5.77625),
    3: (1e10, 1.25406, 2.32572, 11.33401),
    4: (100.0, 14.48223, 0.87438, 1.44178),
    5: (100.0, 5.03859, 2.93141, 6.45358),
    6: (100.0, 1.25406, 0.10262, 13.55711),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00012716, 3.2199e-07, 6.6503e-09),
    9: (0.0, 0.00035003, 4.0513e-05, 1.6543e-07),
    15: (0.0, 0.0021346, -1.3057e-05, 2.1992e-05),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (25.7756, 1.5879, 1.7725),  # 1
        (5.6681, 2.5513, None),
        (20.7456, 1.2445, 1.58313),
        (7.5238, 1.1886, None),
        (7.7066, 2.023, 1.84666),  # 5
        (11.6504, d6, None),
        (0.0, 0.0, None),
        (16.0681, 1.0, 1.6935),
        (47.9698, 0.2157, None),
        (5.6486, 1.8679, 1.741),  # 10
        (-13.4522, 0.8327, None),
        (-12.9172, 1.6811, 1.80518),
        (6.8167, 1.3684, None),
        (-41.9906, 1.5946, 1.6935),
        (31.237, d15, None),  # 15
        (8.0174, 1.8839, 1.51633),
        (-23.5469, d17, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.36, 1.54771),
        (0.0, 0.8, None),  # 20
        (0.0, 0.75, 1.51633),
        (0.0, 1.2, None),  # 22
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
