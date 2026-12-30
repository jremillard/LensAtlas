"""Wide-angle lens, 5 elements, 2.76 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.2361808, -0.2726535, 0.9016111, -2.326265, 4.158331, -4.801424, 3.458351, -1.407159, 0.2453139),
    2: (0.0, 0.4940023, -1.082188, 12.44037, -77.80677, 304.0985, -727.2931, 1062.919, -864.7498, 299.9766),
    4: (0.0, 0.06500759, -1.464787, 16.47071, -115.6263, 499.4146, -1355.261, 2244.113, -2073.013, 819.2444),
    5: (3.094917, -0.02164381, -0.3952532, 2.400197, -12.28609, 37.64756, -70.4888, 78.98768, -48.41743, 12.52079),
    6: (0.0, -0.1998467, 0.1627495, -1.174365, 3.668935, -7.740929, 10.58094, -9.030675, 4.460636, -0.96026),
    7: (0.0, -0.1521684, 0.2180769, -0.6312939, 1.389003, -2.1993, 2.357787, -1.605569, 0.6126507, -0.101801),
    8: (0.0, 0.046212, -0.0002226054, -0.06073701, 0.2188052, -0.3082898, 0.2753918, -0.1547867, 0.03912548, 0.0),
    9: (-4.055519, -0.1212919, 0.01568926, 0.04924524, -0.109127, 0.172238, -0.1423685, 0.07039602, -0.01764497, 0.002097785),
    10: (0.0, 0.04448397, -0.2742867, 0.1891211, 0.009090069, -0.1701494, 0.1711143, -0.086988, 0.02222307, -0.00232419),
    11: (0.0, 0.1232337, -0.4408271, 0.4280397, -0.2470409, 0.08569488, -0.01808036, 0.002417715, -0.0001891354, 0.0),
    12: (0.0, -0.1731471, -0.143928, 0.1605532, -0.0847261, 0.0241846, -0.003821598, 0.0005230131, -8.137837e-05, 0.0),
    13: (-2.03238, -0.1707827, 0.07951514, -0.02560541, 0.005065216, -0.0005268945, 7.101163e-06, 4.548558e-06, -4.610907e-07, 1.41583e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.0982, 0.3821, 1.535),  # 1
    (1.8529, 0.4423, None),
    (0.0, 0.01, None),
    (5.3592, 0.7209, 1.544),
    (-1.8741, 0.044, None),  # 5
    (400.0, 0.2, 1.671),
    (3.8952, 0.1113, None),
    (-17.8032, 0.7889, 1.535),
    (-1.6137, 0.5327, None),
    (0.0, 0.3703, 1.535),  # 10
    (0.0, 0.152, None),
    (1.7958, 0.6474, 1.535),
    (1.1001, 0.55, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.5158, None),  # 15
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
