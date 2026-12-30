"""Miniature camera lens, 7 elements, 4.70 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0233, -0.012978, 0.03337, -0.099989, 0.16255, -0.16361, 0.10037, -0.036183, 0.0068356, -0.00049882),
    2: (-19.3482, -0.0039781, 0.013324, 0.009422, -0.04521, 0.051281, -0.024454, 0.0019906, 0.0021112, -0.00050032),
    3: (34.1175, -0.014257, 0.070073, -0.15125, 0.2772, -0.42599, 0.45777, -0.30526, 0.11193, -0.017132),
    4: (-34.4929, -0.031681, 0.055855, -0.080169, 0.069976, -0.087678, 0.15305, -0.16529, 0.088231, -0.018306),
    6: (-1.9294, -0.12103, 0.050795, 0.014787, -0.21263, 0.70603, -1.1546, 1.0212, -0.47376, 0.090397),
    7: (0.4137, -0.085106, 0.069009, -0.26828, 1.212, -3.3695, 5.797, -5.9767, 3.3437, -0.77772),
    8: (81.9791, 0.019705, 0.16084, -1.0111, 3.9067, -9.6143, 14.893, -14.001, 7.2727, -1.5941),
    9: (80.3857, 0.011298, -0.075722, 0.53356, -2.0471, 4.8094, -7.1887, 6.6684, -3.5144, 0.81292),
    10: (9.5084, -0.091261, -0.058595, 0.31526, -1.1494, 2.774, -4.4916, 4.5139, -2.5508, 0.61534),
    11: (80.6476, -0.068051, -0.12277, 0.35155, -0.72776, 1.0192, -1.0054, 0.67165, -0.27478, 0.051786),
    12: (8.5136, 0.0076727, -0.24022, 0.68321, -1.6033, 2.4506, -2.444, 1.5178, -0.53424, 0.081095),
    13: (-0.1649, 0.029209, -0.04749, 0.059507, -0.066313, 0.050326, -0.025012, 0.0081398, -0.0015556, 0.00012832),
    14: (0.02, -0.084282, 0.043094, -0.011964, 0.0028344, -0.00054236, 7.2234e-05, -6.0393e-06, 2.8298e-07, -5.6586e-09),
    15: (0.0025, -0.11259, 0.045631, -0.015509, 0.003597, -0.00054645, 5.0136e-05, -2.3442e-06, 2.7986e-08, 9.6042e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8302, 0.6577, 1.55),  # 1
    (9.001, 0.1, None),
    (9.0632, 0.2252, 1.55),
    (6.6405, 0.1, None),
    (0.0, 0.1, None),  # 5
    (3.2072, 0.22, 1.67),
    (2.3246, 0.1046, None),
    (9.9035, 0.3701, 1.54),
    (-15.9828, 0.2434, None),
    (-6.3652, 0.3091, 1.67),  # 10
    (-10.9369, 0.2434, None),
    (-4.0501, 0.5739, 1.65),
    (-2.1394, 0.6891, None),
    (-4.3264, 0.546, 1.54),
    (3.3406, 0.4321, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.3352, None),  # 17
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
