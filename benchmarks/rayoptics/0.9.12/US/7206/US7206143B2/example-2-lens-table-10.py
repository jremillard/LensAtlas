"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-9.0288, -0.023412, -0.0008407, -0.012429, 0.0),
    4: (-1.3326, 0.0037822, 0.023627, -0.0029461, 0.0),
    6: (-227.822, 0.027845, -0.010049, 0.0021183, 0.0),
    7: (-4.2976, -9.5415e-05, 0.0027085, 0.0015866, 0.0),
    8: (-3.7754, -0.013483, -0.0010994, 0.00072599, -5.3732e-05),
    9: (-2.8435, -0.013715, 0.00092815, 2.419e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (4.4565, 1.1, 1.52542),
    (-2.1704, 0.2, None),
    (-2.8359, 0.6, 1.58423),
    (6.3875, 0.4007, None),  # 5
    (-7.2815, 0.85, 1.52542),
    (-2.9376, 0.2993, None),
    (1.7581, 1.0, 1.52542),
    (1.4377, 1.5, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.1999, None),  # 11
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
