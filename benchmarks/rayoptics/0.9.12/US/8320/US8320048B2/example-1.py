"""Projection lens, 6 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.0, 0.0619881, -0.00785767, 0.00131173, -0.00019867, 4.81179e-06, -3.54502e-06, 2.35813e-06, -4.24493e-07, 3.30411e-08, -9.7584e-10),
    2: (-1.0, 0.0234938, 0.0120264, -0.00219444, -0.000141495, 1.06233e-05, 1.92512e-06, 8.93649e-07, -1.93273e-07, 1.41346e-08, -3.91085e-10),
    6: (0.0, 0.0, 0.00319509, 0.0, 0.017528, 0.0, -0.0122542, 0.0, 0.00302798, 0.0, 0.0),
    7: (0.0, 0.0, 0.0327452, 0.0, 0.00264792, 0.0, 0.00354601, 0.0, -0.000694095, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.865, 1.05, 1.491),  # 1
    (-6.094, 1.8, None),
    (56.155, 0.4, 1.804),
    (2.366, 5.7, None),
    (0.0, 0.62, None),  # 5
    (5.826, 2.07, 1.6318),
    (7.899, 1.74, None),
    (17.845, 1.38, 1.5174),
    (-2.851, 0.1, None),
    (8.993, 0.29, 1.8467),  # 10
    (2.601, 1.73, 1.4875),
    (-4.62, 4.22, None),
    (0.0, 0.31, 1.4875),
    (0.0, -0.001156332, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
