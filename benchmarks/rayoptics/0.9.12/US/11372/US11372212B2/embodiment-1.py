"""Miniature camera lens, 6 elements, 4.101 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (29.388, 0.1558, -0.23458, -0.7921, 4.0064, -6.4565, 4.4246, -0.7108, 1.2993, -1.677),
    2: (-198.08, -0.052184, 0.42569, -2.3991, 8.0236, -16.172, 21.371, -17.156, 6.9744, -0.83133),
    3: (3.1684, -0.27739, 0.26003, -2.4146, 9.3548, -21.598, 31.294, -27.803, 13.562, -2.7845),
    4: (1.3381, -0.2349, 0.085339, -1.0726, 4.1307, -9.3561, 12.569, -9.7204, 3.9983, -0.69481),
    5: (-13074.0, -0.0030535, -0.093633, 1.2559, -6.9768, 19.165, -31.516, 31.557, -17.405, 3.9953),
    6: (-42.656, -0.46958, 1.0809, -0.69317, -10.855, 46.905, -94.241, 105.17, -62.546, 15.443),
    7: (-21.568, -0.51559, 1.7548, -6.1122, 13.799, -21.791, 26.708, -24.296, 13.582, -3.3514),
    8: (-4.3459, -1.2494, 1.4552, 4.1347, -32.111, 86.959, -117.32, 80.176, -23.915, 1.5033),
    9: (-13.734, 0.851, -10.21, 63.979, -260.55, 642.7, -971.28, 893.61, -464.8, 105.29),
    10: (-0.42471, 2.9387, -14.053, 81.299, -317.99, 795.75, -1266.9, 1243.0, -683.67, 160.21),
    11: (-134.87, -15.933, 45.406, -90.038, 296.01, -862.92, 1489.0, -1455.2, 754.14, -161.41),
    12: (-5.9142, -10.855, 51.917, -217.26, 687.0, -1497.8, 2137.3, -1890.3, 935.05, -197.05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.39, 0.309, 1.5467),  # 1
    (-7.881, 0.028, None),
    (2.662, 0.41, 1.6781),
    (2.027, 0.227, None),
    (70.64, 0.612, 1.5467),  # 5
    (-4.274, 0.571, None),
    (3.507, 0.26, 1.6516),
    (2.445, 0.274, None),
    (7.907, 0.841, 1.5467),
    (-2.477, 0.612, None),  # 10
    (3.95, 0.426, 1.5461),
    (1.176, 0.637, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.228, None),  # 14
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
