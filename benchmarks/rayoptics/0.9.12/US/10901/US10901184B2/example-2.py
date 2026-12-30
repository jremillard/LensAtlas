"""Miniature camera lens, 6 elements, 5.2 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.792023, 0.030023, 0.027812, -0.10129, 0.310506, -0.514924, 0.482475, -0.234836, 0.044612, 0.0),
    2: (0.231531, -0.00662, 0.009737, 0.018704, -0.051355, 0.093215, -0.110518, 0.055977, -0.009707, 0.0),
    3: (0.749825, 0.045, 0.005582, 0.044999, -0.017357, -0.026253, 0.023966, -0.028321, 0.019656, 0.0),
    4: (0.911982, 0.015563, 0.045, 0.045, 0.045, 0.005758, -0.045, -0.045, 0.107, 0.0),
    5: (0.0, -0.227531, 0.09234, 0.159495, -0.037518, -0.133757, 0.09951, -0.02637, 0.00245, 0.0),
    6: (0.0, -0.183493, 0.15488, 0.027769, 0.18777, -0.347773, 0.204436, -0.051954, 0.004923, 0.0),
    7: (-0.3275, -0.119145, 0.079453, -0.236888, 0.606801, -0.636361, 0.336913, -0.093673, 0.010954, 0.0),
    8: (0.868247, -0.130748, 0.071995, -0.121672, 0.195872, -0.093224, -0.00699, 0.013782, -0.002339, 0.0),
    9: (-7.862036, -0.091293, -0.282112, 0.632463, -0.804649, 0.720551, -0.409758, 0.124895, -0.015188, 0.0),
    10: (-3.748801, -0.029846, -0.129297, 0.230979, -0.153612, 0.051642, -0.009311, 0.000859, -3.2e-05, 0.0),
    11: (16.029987, -0.213774, 0.152238, -0.058845, 0.01414, -0.002092, 0.000179, -8e-06, 0.0, 0.0),
    12: (-0.028228, -0.257704, 0.191432, -0.123253, 0.056996, -0.018112, 0.003798, -0.000495, 3.6e-05, -1e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4381, 0.6675, 1.546),  # 1
    (11.5422, 0.149, None),
    (-86.7587, 0.23, 1.667),
    (4.6579, 0.176, None),
    (3.8452, 0.23, 1.644),  # 5
    (2.6767, 0.4928, None),
    (26.6385, 0.3984, 1.644),
    (-11.8563, 0.5771, None),
    (-4.4041, 0.35, 1.546),
    (-4.2759, 0.3362, None),  # 10
    (15.8023, 0.4, 1.536),
    (2.5072, 0.6, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.2897, None),  # 14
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
