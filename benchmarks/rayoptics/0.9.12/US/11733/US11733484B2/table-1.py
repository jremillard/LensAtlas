"""Miniature camera lens, 4 elements, 2.13 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-53.9994, 0.66838, -10.886, 171.36, -2467.5, 23532.0, -141980.0, 518950.0, -1047300.0, 893470.0),
    5: (2.322, -0.35959, -1.5736, 29.519, -321.34, 2205.9, -9326.7, 23438.0, -32118.0, 18436.0),
    6: (-0.0973, -0.41583, 5.2837, 13.346, -229.45, 1494.5, -5736.5, 12980.0, -15917.0, 8197.9),
    7: (-99.0, -2.651, 14.559, -55.23, 169.66, -344.75, 391.43, -145.31, -137.11, 119.07),
    8: (-9.7547, -0.37519, -0.05419, 3.5937, -12.722, 23.828, -27.002, 18.497, -7.0531, 1.1499),
    9: (-2.2613, -0.18435, -0.09034, 0.46813, -0.65136, 0.51036, -0.24584, 0.071764, -0.01164, 0.000803),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2, 1.52),  # 1
    (0.0, 0.3, None),
    (0.0, 0.03, None),
    (1.9396, 0.5243, 1.55),
    (-1.3624, 0.3042, None),  # 5
    (-0.6885, 0.3279, 1.67),
    (-2.9544, 0.1732, None),
    (0.8262, 1.0273, 1.55),
    (1.5324, 0.232, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.316, None),  # 11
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
