"""Wide-angle lens, 6 elements, 3.146 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (2.8503, -0.048479, -0.043679, 0.061802, -0.10562, 0.15614, -0.13407, 0.058608, -0.010173, -0.00023084),
    2: (0.5347, 0.014056, -0.19023, 1.0703, -4.2661, 10.937, -17.389, 16.776, -9.0158, 2.0688),
    3: (-41.7371, 0.013106, -0.045824, -0.72477, 3.825, -10.739, 18.588, -19.689, 11.786, -3.0653),
    4: (9.3573, 0.17464, -1.7466, 10.832, -46.894, 138.11, -267.69, 325.73, -224.63, 66.82),
    6: (-8.073, 0.1928, -1.6283, 9.7424, -40.809, 116.41, -220.38, 263.95, -180.47, 53.56),
    7: (2.0248, -0.16485, 1.0323, -4.0276, 10.772, -20.233, 26.775, -23.295, 11.7, -2.512),
    8: (-88.9, -0.31677, 1.2665, -4.3399, 10.551, -18.304, 22.599, -18.59, 8.9729, -1.9057),
    9: (-3.1764, -0.13448, 0.43555, -0.87065, 1.3138, -1.54, 1.4685, -1.047, 0.46136, -0.090629),
    10: (95.0052, -0.063908, 0.015052, 0.0019535, -0.060844, 0.19465, -0.21696, 0.11728, -0.031029, 0.0030681),
    11: (-1.826, -0.031291, 0.01164, -0.20036, 0.58237, -0.85462, 0.73618, -0.35937, 0.091479, -0.0094588),
    12: (1.2345, -0.21251, 0.1385, -0.01191, -0.02892, 0.028778, -0.01509, 0.0045116, -0.00071679, 4.7178e-05),
    13: (-7.9506, -0.15122, 0.12006, -0.072273, 0.031444, -0.0096164, 0.0019898, -0.00026382, 2.0177e-05, -6.7605e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.6065, 0.27, 1.546),  # 1
    (1.7983, 0.4461, None),
    (-3.7658, 0.322, 1.645),
    (-4.6215, 0.0763, None),
    (0.0, -0.0536, None),  # 5
    (1.8388, 0.8338, 1.546),
    (-1.904, 0.05, None),
    (97.5633, 0.2891, 1.645),
    (2.2972, 0.4488, None),
    (1000.0, 0.7266, 1.536),  # 10
    (-1.4666, 0.5074, None),
    (-2.8754, 0.361, 1.536),
    (1.7787, 0.3525, None),
    (0.0, 0.17, 1.517),
    (0.0, 0.4, None),  # 15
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
