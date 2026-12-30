"""Miniature camera lens, 6 elements, 5.41 mm, f/1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.6301, 0.035453, -0.00013, -0.00649, 0.020796, -0.03159, 0.028333, -0.01508, 0.004408, -0.00055),
    2: (50.0, -0.02719, 0.032948, 0.009079, -0.09636, 0.17533, -0.17182, 0.095489, -0.02784, 0.003257),
    3: (-99.0, -0.0323, 0.050263, -0.02893, -0.01413, 0.054051, -0.05917, 0.033332, -0.00915, 0.000907),
    4: (-26.3114, -0.00527, 0.024306, -0.01122, -0.03928, 0.13303, -0.19547, 0.1598, -0.06953, 0.01273),
    5: (50.0, -0.06773, -0.02344, 0.098604, -0.30153, 0.52428, -0.56696, 0.37423, -0.13788, 0.021881),
    6: (50.0, -0.10884, 0.076607, -0.11317, 0.12859, -0.12505, 0.08559, -0.03619, 0.008427, -0.00083),
    7: (50.0, -0.15001, 0.14095, -0.14136, 0.14907, -0.15155, 0.10763, -0.04723, 0.011626, -0.00123),
    8: (-9.5235, -0.13385, 0.10997, -0.09362, 0.083689, -0.06697, 0.037231, -0.01286, 0.002501, -0.00021),
    9: (-67.424, -0.03827, -0.01066, 0.019023, -0.01719, 0.009611, -0.00342, 0.000723, -8e-05, 3.53e-06),
    10: (-7.6704, -0.0115, -0.01149, 0.011349, -0.00693, 0.002801, -0.00067, 8.96e-05, -6.3e-06, 1.76e-07),
    11: (0.0475, -0.11694, 0.069688, -0.02789, 0.007698, -0.00137, 0.000155, -1.1e-05, 4.25e-07, -7.2e-09),
    12: (-20.114, -0.05526, 0.024946, -0.00777, 0.001639, -0.00024, 2.29e-05, -1.4e-06, 5.09e-08, -8e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1297, 0.8542, 1.55),  # 1
    (81.1764, 0.05, None),
    (-20.6768, 0.4461, 1.63),
    (7.6269, 0.4547, None),
    (-46.6814, 0.4285, 1.55),  # 5
    (-22.5761, 0.2052, None),
    (27.2051, 0.33, 1.68),
    (13.6344, 0.5142, None),
    (9.4766, 0.5348, 1.55),
    (-4.8484, 1.0536, None),  # 10
    (-4.4998, 0.5577, 1.54),
    (3.0131, 0.4617, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1297, None),  # 14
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
