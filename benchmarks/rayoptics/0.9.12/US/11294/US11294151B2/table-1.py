"""Miniature camera lens, 7 elements, 4.816 mm, f/1.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24
    1: (0.0, -6.04e-06, 0.00447, -0.00598, 0.00486, -0.00193, 0.00033, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (4.261, -0.0319, 0.0152, -0.025, 0.0214, -0.0103, 0.00197, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-8.802, -0.0605, 0.0241, -0.00764, 0.0147, -0.0118, 0.00322, -2.87e-05, 0.0, 0.0, 0.0, 0.0),
    4: (-5.579, -0.0165, -0.0115, 0.0343, -0.0352, 0.0227, -0.0054, -0.000173, 0.0, 0.0, 0.0, 0.0),
    5: (4.781, -0.0174, 0.00191, -0.0218, 0.00552, 0.0114, -0.00458, -1.14e-05, 0.0, 0.0, 0.0, 0.0),
    6: (19.877, -0.00822, 0.0114, -0.017, 0.00229, 0.0227, -0.0215, 0.0069, 0.0, 0.0, 0.0, 0.0),
    7: (68.594, -0.0498, -0.0449, 0.0547, -0.0744, 0.0558, -0.0195, 0.00196, -0.00101, 0.00128, -0.00018, 2e-05),
    8: (100.003, -0.085, 0.0129, -0.016, -0.00557, 0.00783, -0.000381, -0.000108, -0.000344, -0.000183, 0.000164, 2.48e-06),
    9: (-99.705, -0.0752, 0.0469, -0.0278, 0.000882, 0.000658, 0.00122, -0.000176, -0.000356, 9.69e-05, -1.04e-06, 1.39e-06),
    10: (-81.558, -0.0745, 0.0424, -0.0176, 0.00364, -0.000479, 4.97e-05, 1.25e-06, 9.82e-07, -4.38e-07, -2.44e-09, -5.35e-09),
    11: (-76.733, -0.00577, -0.00809, -0.00194, 0.000926, -0.000101, -1.3e-06, -9.21e-08, 1.54e-07, 5.55e-08, 5.39e-09, -2.44e-09),
    12: (-2.606, 0.0906, -0.0314, 0.00307, 0.000106, -1.47e-05, -3.42e-06, 1.07e-07, 2.39e-08, 5.18e-08, -1.4e-08, 1.09e-09),
    13: (-6.698, -0.0205, 0.00633, -0.00049, -1.2e-05, 1.91e-06, 1.53e-07, -2.97e-09, 1.48e-11, -1.95e-10, -3.57e-12, 1.29e-12),
    14: (0.212, -0.067, 0.0199, -0.0054, 0.00096, -0.000103, 5.59e-06, -6.77e-08, -1.94e-09, -1.49e-10, -9.73e-12, 9.37e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.996, 0.731, 1.652),  # 1
    (3.34, 0.165, None),
    (2.67, 0.194, 1.661),
    (1.949, 0.069, None),
    (3.272, 0.49, 1.544),  # 5
    (18.556, 0.42, None),
    (-10.394, 0.301, 1.661),
    (-43.528, 0.165, None),
    (6.207, 0.377, 1.661),
    (5.684, 0.375, None),  # 10
    (5.785, 0.781, 1.544),
    (-1.992, 0.252, None),
    (-1.797, 0.441, 1.535),
    (3.78, 0.2, None),
    (0.0, 0.21, 1.517),  # 15
    (0.0, 0.578, None),  # 16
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
