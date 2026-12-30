"""Miniature camera lens, 7 elements, 4.07 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.2165, -0.01512, 0.014769, -0.10973, 0.23983, -0.32099, 0.26769, -0.13255, 0.035566, -0.00401),
    3: (0.662, 0.055236, -0.24134, 0.13518, 0.34134, -0.74216, 0.71968, -0.39273, 0.1151, -0.01426),
    4: (0.5241, 0.083019, -0.18515, -0.11306, 1.0916, -2.1564, 2.3932, -1.5977, 0.59618, -0.09586),
    5: (11.8591, -0.02417, 0.006234, -0.03653, 0.070512, 0.087395, -0.40142, 0.50779, -0.28741, 0.060963),
    6: (-5.1625, -0.07921, 0.036325, 0.094232, -0.36369, 1.0025, -1.6718, 1.5906, -0.79904, 0.16278),
    7: (-0.4957, -0.06764, 0.049656, 0.024953, -0.09594, 0.32664, -0.63902, 0.68625, -0.37025, 0.078134),
    8: (99.0, -0.04479, 0.097092, -0.59921, 1.906, -4.0045, 5.4293, -4.536, 2.1194, -0.41891),
    9: (99.0, -0.1143, 0.073499, 0.009811, -0.37535, 0.69303, -0.70789, 0.49477, -0.21894, 0.044149),
    10: (35.1183, -0.23145, 0.23865, -0.52957, 1.3171, -2.4717, 2.7737, -1.7602, 0.58868, -0.08219),
    11: (60.2527, -0.2024, 0.17815, -0.36077, 0.7381, -1.0343, 0.88344, -0.43853, 0.11637, -0.01276),
    12: (-99.0, -0.04597, -0.04862, 0.010247, 0.046805, -0.06256, 0.033227, -0.00752, 0.00048, 3.24e-05),
    13: (-6.4531, -0.02714, -0.06211, 0.08113, -0.06497, 0.04014, -0.01568, 0.003509, -0.00041, 1.97e-05),
    14: (-1.216, -0.14605, 0.033547, 0.014965, -0.00459, -0.00108, 0.000698, -0.00013, 1.19e-05, -4.2e-07),
    15: (-10.1267, -0.13393, 0.094662, -0.05517, 0.023593, -0.00708, 0.001421, -0.00018, 1.31e-05, -4.1e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3851, None),  # 1
    (1.9726, 0.4063, 1.55),
    (2.9438, 0.03, None),
    (2.5625, 0.6345, 1.55),
    (19.8517, 0.0037, None),  # 5
    (3.0023, 0.22, 1.67),
    (1.9438, 0.3221, None),
    (62.5109, 0.4339, 1.55),
    (-30.1801, 0.1265, None),
    (18.1132, 0.3, 1.67),  # 10
    (12.268, 0.2884, None),
    (200.0, 0.65, 1.55),
    (-1.4225, 0.2942, None),
    (-3.6404, 0.3, 1.54),
    (1.5466, 0.2912, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.4782, None),  # 17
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
