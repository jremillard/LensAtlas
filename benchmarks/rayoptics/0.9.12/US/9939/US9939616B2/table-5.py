"""Miniature camera lens, 6 elements, 4.2593 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.6685, -0.0076, -0.0625, 0.4081, -1.8271, 4.7926, -7.7225, 7.4231, -3.8931, 0.8552),
    2: (-4.2065, -0.0472, -0.2742, 1.3839, -5.9644, 15.5061, -24.3788, 23.8524, -13.3885, 3.24),
    3: (-9.6158, -0.0233, -0.3056, 1.5292, -6.0383, 14.6632, -21.3, 19.2681, -10.1947, 2.3773),
    4: (0.0, -0.0307, -0.0149, 0.0548, -0.2267, 0.7811, -1.528, 1.6602, -0.9755, 0.2413),
    5: (45.1637, -0.0693, 0.0786, -0.6452, 3.0636, -9.1504, 16.5685, -17.881, 10.6005, -2.6648),
    6: (-10.4324, 0.0302, -0.0321, 0.2207, -0.9162, 2.3055, -3.6528, 3.5581, -1.9205, 0.4398),
    7: (0.0, -0.0361, -0.0614, -0.0479, 0.633, -1.4454, 1.7584, -1.2628, 0.5051, -0.0876),
    8: (0.0, 0.0008, -0.1448, 0.1413, 0.0151, -0.1284, 0.1192, -0.0546, 0.0126, -0.0012),
    9: (0.0, 0.1156, -0.1309, 0.0688, -0.0364, 0.0173, -0.0045, 6.1321e-05, 0.0002, -2.9723e-05),
    10: (0.0, -0.1132, 0.2919, -0.3358, 0.217, -0.0895, 0.0241, -0.0041, 0.0004, -1.7585e-05),
    11: (-6.4679, -0.1468, 0.0715, -0.0137, -0.0083, 0.0057, -0.0014, 0.0002, -1.265e-05, 3.4602e-07),
    12: (-3.6389, -0.1096, 0.0569, -0.0223, 0.0058, -0.0011, 0.0001, -1.2326e-05, 6.3599e-07, -1.4391e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7886, 0.4076, 1.546),  # 1
    (2.2875, 0.0506, None),
    (2.9812, 0.4535, 1.546),
    (-12.0753, 0.03, None),
    (6.8711, 0.24, 1.656),  # 5
    (2.8029, 0.4486, None),
    (-56.3, 0.299, 1.656),
    (-32.4897, 0.4, None),
    (10.7498, 0.6067, 1.546),
    (8.3894, 0.2655, None),  # 10
    (1.413, 0.7085, 1.546),
    (1.1835, 0.33, None),
    (0.0, 0.21, None),
    (0.0, 0.718, None),  # 14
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
