"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-13.3576, -0.019824, -0.0057656, -0.0075488, 0.0),
    4: (0.1911, -0.0096408, 0.019505, 0.0027521, 0.0),
    6: (-24.7942, 0.015258, -0.0016199, 0.00054007, 0.0),
    7: (-1.5005, 0.0022962, -0.0020233, 0.0013299, 0.0),
    8: (-2.6822, -0.01474, -0.00052372, 0.00032137, -1.6414e-05),
    9: (-3.1089, -0.013381, -0.00030394, 0.00010577, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (6.058, 1.5603, 1.51633),
    (-1.8365, 0.5244, None),
    (-1.8113, 0.6, 1.6727),
    (60.9001, 0.3011, None),  # 5
    (-3.4702, 1.2135, 1.65844),
    (-2.0141, 0.2, None),
    (1.9471, 1.0, 1.52542),
    (1.6329, 1.5, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.3681, None),  # 11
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
