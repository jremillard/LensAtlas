"""Miniature camera lens, 5 elements, 2.48 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-13.4317, 0.73471, -2.8013, 13.088, -87.236, 595.26, -3055.9, 9768.4, -17111.0, 12473.0),
    5: (1.071, -0.24227, 0.45343, -13.386, 128.01, -788.72, 2992.2, -6800.4, 8473.7, -4444.6),
    6: (93.3851, -0.56986, 0.83882, -10.233, 54.022, -141.7, 5.8494, 955.67, -2063.3, 1379.6),
    7: (-99.0, -0.35896, 1.1241, -7.0311, 31.642, -93.449, 180.79, -216.84, 150.14, -46.697),
    8: (-15.2741, -0.06913, 0.50136, -2.7685, 10.797, -25.124, 35.138, -29.302, 13.454, -2.6145),
    9: (-1.1731, 0.87083, -2.9139, 8.0966, -17.211, 26.623, -26.82, 16.287, -5.4056, 0.75411),
    10: (-37.8762, -0.23938, -0.01746, 0.3235, -0.35761, 0.2177, -0.08347, 0.019838, -0.00265, 0.000152),
    11: (-4.2677, -0.29596, 0.33368, -0.31027, 0.21794, -0.10908, 0.036864, -0.00786, 0.000944, -4.8e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2, 1.52),  # 1
    (0.0, 0.4, None),
    (0.0, -0.106, None),
    (1.2903, 0.4114, 1.55),
    (7.2395, 0.3117, None),  # 5
    (-7.18, 0.2752, 1.67),
    (6.8552, 0.1714, None),
    (-4.3742, 0.7176, 1.55),
    (-0.6255, 0.0824, None),
    (1.5554, 0.2744, 1.55),  # 10
    (0.4794, 0.3908, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.4701, None),  # 13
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
