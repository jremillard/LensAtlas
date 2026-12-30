"""Miniature camera lens, 8 elements, 4.525 mm, f/1.967. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0436, 0.0239, 0.002, 0.0102, -0.0326, 0.0617, -0.0739, 0.0524, -0.0207, 0.0033),
    2: (0.9904, -0.0368, 0.0259, -0.0617, 0.1386, -0.234, 0.2546, -0.1718, 0.0657, -0.0109),
    3: (-3.9564, -0.0884, 0.1088, -0.1533, 0.3592, -0.6753, 0.8522, -0.6651, 0.2926, -0.0554),
    4: (-5.6918, -0.0649, 0.1105, -0.2011, 0.5767, -1.2513, 1.78, -1.5333, 0.728, -0.1442),
    5: (-9.7917, -0.0484, 0.0292, -0.2324, 0.6382, -1.2284, 1.519, -1.1476, 0.482, -0.0847),
    6: (-1.0507, -0.0971, 0.0812, -0.1864, 0.2461, -0.2826, 0.2398, -0.1362, 0.0497, -0.0092),
    7: (5.2465, -0.2251, 0.1448, -0.3845, 0.8809, -1.3778, 1.3741, -0.8457, 0.2961, -0.0454),
    8: (-11.2424, -0.1619, 0.0779, -0.1744, 0.3448, -0.4298, 0.3405, -0.1661, 0.0452, -0.0051),
    9: (-27.3339, -0.0243, 0.035, -0.1065, 0.1227, -0.087, 0.0458, -0.0182, 0.0044, -0.0004),
    10: (-1.3998, 0.1111, -0.1364, 0.0906, -0.0469, 0.0225, -0.0076, 0.0015, -0.0001, 0.0),
    11: (-2.3975, 0.0488, -0.1065, 0.0613, -0.0334, 0.0155, -0.0045, 0.0007, -0.0001, 0.0),
    12: (-0.0025, -0.0192, 0.0252, -0.0149, 0.0045, -0.0007, 0.0001, 0.0, 0.0, 0.0),
    13: (-8.2078, 0.0328, -0.0493, 0.0331, -0.0128, 0.003, -0.0004, 0.0, 0.0, 0.0),
    14: (-46.5557, 0.126, -0.1472, 0.0837, -0.027, 0.005, -0.0005, 0.0, 0.0, 0.0),
    15: (-98.5085, -0.0818, -0.0107, 0.0547, -0.0314, 0.0088, -0.0014, 0.0001, 0.0, 0.0),
    16: (-1.2302, -0.1994, 0.1026, -0.0363, 0.0088, -0.0015, 0.0002, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.783, 0.68, 1.546),  # 1
    (7.721, 0.165, None),
    (17.012, 0.23, 1.677),
    (4.52, 0.231, None),
    (6.723, 0.458, 1.546),  # 5
    (13.699, 0.186, None),
    (5.77, 0.26, 1.677),
    (6.001, 0.372, None),
    (-6.234, 0.724, 1.546),
    (-1.6, 0.025, None),  # 10
    (-9.639, 0.251, 1.546),
    (-7.983, 0.025, None),
    (-7.023, 0.4, 1.546),
    (-8.534, 0.242, None),
    (-5.433, 0.23, 1.546),  # 15
    (1.993, 0.162, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.647, None),  # 18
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
