"""Miniature camera lens, 3 elements, 4.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1928, 0.0080643, -0.01888, 0.18767, -0.60247, 1.0816, -0.97394, 0.36385, 0.0, 0.0),
    2: (8.0953, -0.00056262, 0.012301, -0.13183, 0.38361, -0.63266, 0.50336, -0.14563, 0.0, 0.0),
    3: (-24.236, -0.34851, -0.63813, 9.7289, -157.32, 1451.5, -8256.8, 28087.0, -52495.0, 41423.0),
    4: (-99.0, 0.24799, -0.41124, -3.6068, 50.798, -323.46, 1218.5, -2769.0, 3508.1, -1901.1),
    5: (-22.9938, -0.062116, 0.078418, 0.098898, -0.25247, 0.2824, -0.27502, 0.19632, -0.063552, 0.0027381),
    6: (14.1828, -0.16758, 0.04659, -0.055523, 0.18956, -0.38771, 0.47681, -0.36868, 0.16241, -0.030356),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.0428, 0.6833, 1.53),  # 1
    (3.2176, 0.842, None),
    (-3.9183, 0.24, 1.62),
    (3.5788, 0.4526, None),
    (5.2361, 0.4099, 1.53),  # 5
    (5.5719, 0.4623, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4044, None),  # 8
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
