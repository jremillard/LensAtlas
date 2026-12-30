"""Miniature camera lens, 4 elements, 1.09 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.055  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-20.867, 1.2474, -30.047, 256.52, -5375.2, 42924.0, -192620.0, 406480.0),
    3: (3.0678, -3.3947, 31.269, -746.39, 8521.5, -49525.0, 109940.0, 45272.0),
    4: (-0.62845, -3.2572, 104.86, -1224.2, 9844.2, -45994.0, 94407.0, -23993.0),
    5: (0.15157, -4.2147, 89.127, -907.2, 5538.2, -19168.0, 27384.0, -653.99),
    6: (84.833, 2.1286, -11.597, 105.08, -2906.2, 30133.0, -139520.0, 251490.0),
    7: (-8.6378, 4.1029, -62.885, 586.19, -3203.4, 8182.1, -1839.7, -14922.0),
    8: (-10.091, -0.22307, -60.676, 601.82, -3064.1, 7404.2, -6627.4, 101.99),
    9: (-4.5639, -3.4773, 11.929, -29.418, 21.152, 46.899, -77.023, -8.9583),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.012, None),  # 1
    (1.002, 0.285, 1.54),
    (-0.916, 0.12, None),
    (-0.33, 0.16, 1.64),
    (-0.564, 0.02, None),  # 5
    (-4.014, 0.198, 1.54),
    (-0.519, 0.02, None),
    (0.627, 0.149, 1.64),
    (0.351, 0.349, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.118, None),  # 11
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
