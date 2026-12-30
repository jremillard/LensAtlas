"""Miniature camera lens, 6 elements, 4.829 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.7508, 0.01975, -0.006584, 0.03355, -0.04903, 0.03713, -0.01345, 0.00155),
    3: (47.57, -0.1382, 0.2906, -0.4689, 0.5269, -0.3927, 0.1669, -0.03077),
    4: (97.61, -0.1509, 0.3998, -0.6904, 0.8591, -0.7022, 0.3281, -0.06526),
    5: (-20.58, -0.01441, 0.2678, -0.6633, 1.09, -1.094, 0.6014, -0.1372),
    6: (58.15, -0.1277, 0.1112, -0.2879, 0.3966, -0.3875, 0.2187, -0.04839),
    7: (86.08, -0.1394, 0.1688, -0.3262, 0.3818, -0.2736, 0.1078, -0.01316),
    8: (-31.27, -0.1949, 0.1735, -0.1233, 0.04752, -0.005036, -0.001193, 0.0002143),
    9: (-9.074, -0.186, 0.09769, -0.04182, 0.001426, 0.006749, -0.002138, 0.0001898),
    10: (0.1834, -0.01229, -0.02359, 0.0195, -0.01328, 0.003371, -0.000268, 7.004e-07),
    11: (-4.641, 0.03373, -0.01555, 0.02061, -0.01712, 0.00596, -0.0009361, 5.541e-05),
    12: (-0.6629, 0.05285, -0.03467, 0.0156, -0.003376, 0.0003949, -2.427e-05, 6.227e-07),
    13: (-92.22, -0.01235, -0.002999, 0.00139, -0.0002984, 3.432e-05, -1.929e-06, 4.138e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.549, None),  # 1
    (1.753, 0.878, 1.54),
    (8.813, 0.049, None),
    (11.932, 0.242, 1.67),
    (3.938, 0.363, None),  # 5
    (487.503, 0.231, 1.67),
    (-1393.791, 0.374, None),
    (6.198, 0.367, 1.54),
    (3.465, 0.29, None),
    (7.858, 0.574, 1.54),  # 10
    (-2.207, 0.755, None),
    (-1.87, 0.429, 1.54),
    (8.13, 0.308, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.411, None),  # 15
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
