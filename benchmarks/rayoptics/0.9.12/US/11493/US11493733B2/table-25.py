"""Miniature camera lens, 8 elements, 3.9 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.2272, -0.01162, -0.0128, 0.020714, -0.05808, 0.075255, -0.05884, 0.026532, -0.00639, 0.000646),
    2: (-31.2116, -0.05352, -0.02412, 0.19997, -0.39028, 0.42383, -0.28939, 0.12322, -0.02993, 0.003168),
    4: (67.349, -0.05528, -0.13142, 0.69275, -1.392, 1.841, -1.8117, 1.3118, -0.59869, 0.12418),
    5: (-12.9427, 0.09628, -0.72088, 1.4707, -0.94633, -1.5806, 4.083, -3.8894, 1.8399, -0.35345),
    6: (-14.4486, 0.13515, -0.5828, 0.44824, 2.0947, -7.7348, 12.953, -12.495, 6.8165, -1.6531),
    7: (-2.7408, 0.005288, -0.08257, 0.14123, -0.36079, 0.61126, -0.02819, -1.4898, 2.0371, -0.85328),
    8: (64.392, -0.10764, 0.14166, -1.1315, 4.5219, -11.799, 19.701, -20.475, 12.167, -3.1357),
    9: (74.6431, -0.17527, -0.03743, -0.01081, 0.21948, -0.73344, 1.4391, -1.5804, 0.91257, -0.21537),
    10: (-83.1366, -0.22725, 0.16758, -0.82025, 1.859, -2.3225, 1.309, 0.28265, -0.73148, 0.24989),
    11: (70.4433, -0.18477, 0.31637, -0.8726, 1.6117, -1.8734, 1.2004, -0.32259, -0.03142, 0.025968),
    12: (-99.0, -0.21947, 0.29257, -0.11205, -0.55094, 1.3877, -1.635, 1.0193, -0.31513, 0.037351),
    13: (-13.2729, -0.18383, 0.002942, 0.49491, -1.35, 1.9774, -1.7403, 0.90187, -0.25102, 0.028832),
    14: (3.1001, 0.025827, -0.31411, 0.71213, -1.1909, 1.336, -0.97715, 0.44106, -0.11164, 0.012205),
    15: (-22.7851, -0.06173, 0.18126, -0.36601, 0.43406, -0.31196, 0.13713, -0.03608, 0.005224, -0.00032),
    16: (-1.0957, -0.24042, 0.16043, -0.09023, 0.064379, -0.03161, 0.009045, -0.00148, 0.000128, -4.5e-06),
    17: (-12.6483, -0.14871, 0.11001, -0.0595, 0.023372, -0.00661, 0.001286, -0.00016, 1.18e-05, -3.8e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0394, 0.6736, 1.55),  # 1
    (55.7663, 0.0704, None),
    (0.0, 0.04, None),
    (15.5406, 0.23, 1.67),
    (5.3229, 0.0418, None),  # 5
    (4.69, 0.23, 1.67),
    (3.6036, 0.1975, None),
    (8.4796, 0.4733, 1.55),
    (-9.7792, 0.1373, None),
    (17.7411, 0.25, 1.67),  # 10
    (21.2736, 0.184, None),
    (-37.4191, 0.23, 1.67),
    (25.3518, 0.1492, None),
    (9.7709, 0.5002, 1.55),
    (-2.1031, 0.4084, None),  # 15
    (-3.118, 0.23, 1.54),
    (1.6491, 0.2208, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.4736, None),  # 19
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
