"""Zoom lens, 9 elements, 4.8 to 23.06 mm, f/3.4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d12, d15
    1: (15.88, 2.22, 2.59),
    2: (5.07, 7.39, 2.83),
    3: (0.15, 19.37, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000345156, -3.5037e-06, 4.0269e-09, 0.0),
    2: (-1.443, 0.000484147, 6.49666e-06, -2.30715e-07, 0.0),
    6: (0.0, -0.00014908, 3.64691e-05, -1.03068e-06, 0.0),
    8: (0.0, 0.000438403, 0.000144903, -2.92305e-06, 0.0),
    11: (0.0, 0.00143924, -0.000176727, 2.61305e-05, 0.0),
    15: (0.0, 0.00015, -3e-06, 0.0, 0.0),
    16: (0.0, -0.0011429, -2.679e-05, 1.04245e-06, 0.0),
    17: (0.0, 0.000185833, -0.000166266, 1.12858e-05, -2.90326e-07),
}  # fmt: skip


def rows(d4, d12, d15):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-24.021, 0.85, 1.85135),  # 1
        (6.789, 1.3, None),
        (11.146, 1.8, 2.0018),
        (35.604, d4, None),
        (0.0, 0.0, None),  # 5
        (5.07, 1.5, 1.85135),
        (18.531, 0.8, 1.902),
        (4.756, 0.15, None),
        (5.097, 1.37, 2.00069),
        (4.1, 1.78, 1.497),  # 10
        (-21.272, 0.5, None),
        (0.0, d12, None),
        (-100.0, 0.6, 1.883),
        (10.71, 2.3, 1.73077),
        (-10.334, d15, None),  # 15
        (-10.328, 0.85, 1.5254),
        (-65.108, 0.1, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.37, None),  # 21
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))
