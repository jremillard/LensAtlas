"""Miniature camera lens, 5 elements, 4.15 mm, f/1.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.4491, 0.0065189, 0.0031475, -0.0017389, 0.00013535, 0.00011388, -2.6022e-06, -9.2316e-06, 0.0, 0.0),
    2: (0.0, 0.0033538, -0.0076042, 0.0054054, -0.0021681, 0.00020824, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -0.0031686, -0.049523, 0.05929, -0.050635, 0.024109, -0.0060651, 0.00058357, 0.0, 0.0),
    4: (24.8144, -0.030532, 0.015141, -0.019576, 0.010466, -0.004137, 0.00091558, -8.444e-05, 0.0, 0.0),
    5: (0.0, -0.089103, 0.081498, -0.058791, 0.024212, -0.0058475, 0.00056344, 0.0, 0.0, 0.0),
    6: (0.0, -0.10768, 0.0069169, 0.060429, -0.068698, 0.037333, -0.011544, 0.0020262, -0.00018421, 6.7776e-06),
    7: (0.0, -0.10115, 0.050621, -0.033714, 0.014123, -0.0038113, 0.00058188, -3.7362e-05, 0.0, 0.0),
    8: (-0.3875, 0.018898, -0.0027259, 5.9233e-05, 7.7954e-05, 1.5994e-05, -3.0056e-06, 0.0, 0.0, 0.0),
    9: (-0.934, 0.018593, 0.0010344, -5.1294e-05, -1.2232e-05, 7.818e-07, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -0.0071029, 0.0023984, -0.00075319, 8.8979e-05, -4.8672e-06, 1.0435e-07, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8793, 0.7528, 1.85),  # 1
    (5.1725, 0.7239, None),
    (28.0156, 0.6288, 1.53),
    (19.6095, 0.2131, None),
    (6.2628, 0.4633, 1.53),  # 5
    (4.6294, 0.2964, None),
    (3.1745, 1.1541, 1.53),
    (-2.1395, 0.4782, None),
    (-1.733, 0.4, 1.53),
    (10.277, 0.1702, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.52, None),  # 12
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
