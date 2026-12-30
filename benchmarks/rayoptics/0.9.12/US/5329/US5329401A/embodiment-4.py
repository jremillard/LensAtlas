"""Zoom lens, 13 elements, 18.399 to 27.3 mm, f/4.07 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.92  # no value depends on it

POSITIONS = {  # d7, d12, d15, d22
    1: (20.808, 3.914, 5.867, 34.997882),
    2: (7.653, 6.449, 3.333, 39.219154),
    3: (2.694, 7.934, 1.847, 41.693886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.112e-06, -1.0463e-09, 2.6766e-13, 9.4821e-16),
}  # fmt: skip


def rows(d7, d12, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (90.937, 2.5, 1.79668),  # 1
        (31.382, 13.0, None),
        (-278.297, 1.5, 1.84042),
        (27.974, 4.0, 1.77279),
        (30.032, 8.01, None),  # 5
        (43.281, 4.7, 1.80458),
        (215.269, d7, None),
        (22.602, 1.5, 1.7552),
        (12.892, 5.0, 1.4645),
        (-42.867, 0.1, None),  # 10
        (27.354, 2.0, 1.5186),
        (41.149, d12, None),
        (-55.604, 1.5, 1.6968),
        (16.631, 2.0, 1.73038),
        (66.434, d15, None),  # 15
        (17.545, 3.0, 1.73038),
        (17.053, 3.0, None),
        (-27.216, 3.0, 1.6516),
        (-19.139, 0.1, None),
        (97.697, 9.0, 1.603),  # 20
        (-11.988, 1.5, 1.73038),
        (-33.438, d22, None),  # 22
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
