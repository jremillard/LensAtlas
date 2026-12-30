"""Miniature camera lens, 6 elements, 3.13 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.8265, 0.0086803, 0.34519, -1.318, 1.1984, 2.0282, -3.6199),
    3: (-4.0482, -0.075541, -0.13257, 0.43824, -1.2998, 0.66948, -0.34242),
    4: (-16.088, -0.21967, 0.47331, -1.1747, 1.1553, 0.01431, -1.9141),
    5: (-5.7897, -0.25963, 0.38748, -0.32281, 0.10281, -0.27697, 0.11116),
    6: (-1.6237, -0.16535, -0.063021, 0.11788, -0.11359, -0.11044, 0.12591),
    7: (-1.0, 0.0042732, -0.18577, 0.029815, 0.0050406, 0.028787, 0.0027177),
    8: (-1.5693, 0.37123, -0.85438, 1.143, -0.92415, 0.59624, -0.20661),
    9: (-2.3513, 0.12315, -0.2749, 0.33235, -0.24204, 0.13039, -0.031864),
    10: (-20.0, -0.13859, 0.17149, -0.098879, 0.014634, 0.0015814, -0.00028098),
    11: (-4.7773, -0.056386, 0.0037777, 0.10819, -0.085354, 0.025726, -0.0029866),
    12: (-4.7432, -0.123, 0.03405, -0.006324, 0.00045304, 0.00019031, -4.044e-05),
    13: (-4.9064, -0.075427, 0.022913, -0.0062205, 0.0010703, -0.00012687, 7.6515e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.086, None),  # 1
    (1.831, 0.384, 1.544),
    (3.732, 0.145, None),
    (2.642, 0.232, 1.633),
    (1.76, 0.132, None),  # 5
    (2.434, 0.468, 1.544),
    (-8.297, 0.354, None),
    (-0.811, 0.232, 1.633),
    (-1.271, 0.05, None),
    (-36.324, 0.631, 1.544),  # 10
    (-0.774, 0.103, None),
    (2.886, 0.335, 1.544),
    (0.641, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.486, None),  # 15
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
