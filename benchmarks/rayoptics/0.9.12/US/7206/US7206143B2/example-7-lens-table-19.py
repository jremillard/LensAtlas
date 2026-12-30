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
    2: (-2.2181, -0.012931, 0.0097714, -0.012065, 0.0),
    3: (0.0, 0.013343, 0.0069215, -0.0085398, 0.0),
    4: (0.0, -0.025854, 0.0079194, 0.0017619, 0.0),
    5: (0.0, -0.032749, -0.014779, 0.0046729, 0.0),
    6: (0.0, 0.080638, -0.02514, 0.002647, 0.0),
    7: (-0.3492, -0.002687, 0.018093, -0.0026323, 0.0),
    8: (-3.5008, -0.016963, -0.0039215, 0.0013806, -9.3729e-05),
    9: (-2.2807, -0.03286, 0.002748, -1.8399e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (4.2226, 0.8904, 1.52542),
    (-3.7513, 0.2, None),
    (32.1671, 0.6, 1.58423),
    (2.0997, 0.3982, None),  # 5
    (143.1654, 1.0976, 1.52542),
    (-3.1397, 0.4638, None),
    (1.6585, 0.8, 1.52542),
    (1.3917, 1.5, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.2, None),  # 11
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
