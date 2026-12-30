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
    2: (-45.2051, -0.023064, -0.0083597, -0.006078, 0.0),
    3: (0.0, -0.023436, 0.0012593, -0.00032496, 0.0),
    4: (0.2908, -0.015249, 0.023548, 0.0022143, 0.0),
    5: (0.0, 0.0068533, -0.0033852, -0.0014124, 0.0),
    6: (-14.2402, 0.013445, -0.0024238, -0.0013253, 0.0),
    7: (-1.5908, 0.0021994, -0.0023496, 0.0015856, 0.0),
    8: (-3.1048, -0.012865, -0.0014132, 0.00044014, -2.1379e-05),
    9: (-3.2141, -0.014652, -0.00028983, 0.00010829, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (8.3641, 1.283, 1.51291),
    (-2.2018, 0.6575, None),
    (-1.9227, 0.6, 1.58423),
    (-12.2576, 0.3774, None),  # 5
    (-2.4809, 0.9537, 1.52542),
    (-1.7016, 0.2, None),
    (1.7817, 0.9584, 1.52542),
    (1.5158, 1.5, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.425, None),  # 11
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
