"""Wide-angle lens, 6 elements, 2.26 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-88.6095, 0.15734, -0.10952, 0.059866, -0.02366, 0.0064309, -0.0011665, 0.00013431, -8.8585e-06, 2.5485e-07),
    2: (-1.0, 0.2353, -0.1009, -0.055951, 0.16329, -0.15292, 0.074148, -0.019887, 0.0028153, -0.00016503),
    3: (-7.9899, -0.022747, -0.029788, -0.58537, 2.5422, -6.6826, 11.29, -11.401, 6.2786, -1.4599),
    4: (-9.6591, -0.014354, -0.14699, 0.70697, -3.0205, 8.4231, -11.125, 3.0493, 7.9488, -6.1691),
    5: (-6.9751, 0.0068304, -0.070059, 0.56624, -4.0439, 16.241, -39.314, 50.603, -27.011, 0.0),
    6: (2.2299, -0.11394, 0.015283, -0.4568, 2.5148, -10.169, 25.451, -38.71, 32.453, -11.645),
    7: (86.8527, -0.35823, 0.36781, -1.5343, 4.8385, -10.67, 14.369, -10.625, 3.2918, 0.0),
    8: (-17.1956, -0.24024, 0.16221, -0.0090163, -0.12059, 0.14665, -0.085558, 0.025635, -0.0030959, 0.0),
    9: (90.0, -0.01395, -0.16288, 0.42771, -0.53407, 0.40444, -0.19531, 0.059088, -0.010237, 0.00077561),
    10: (-1.3998, 0.17505, -0.29369, 0.31338, -0.25601, 0.15286, -0.061505, 0.015601, -0.0022361, 0.00013711),
    11: (-11.6012, -0.0032607, -0.039649, 0.025419, -0.0082067, 0.0015408, -0.00017173, 1.0923e-05, -3.4484e-07, 3.3992e-09),
    12: (-3.9428, -0.038611, 0.0062302, 0.00010561, -0.0002486, 4.5451e-05, -3.8879e-06, 1.602e-07, -1.985e-09, -3.4017e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.8164, 0.3303, 1.55),  # 1
    (4.7851, 0.7454, None),
    (2.7178, 0.28, 1.62),
    (5.7125, 0.153, None),
    (7.1059, 0.5787, 1.55),  # 5
    (-2.4184, 0.3595, None),
    (-9.1399, 0.28, 1.67),
    (5.1543, 0.1, None),
    (-58.8472, 1.4808, 1.55),
    (-0.8909, 0.03, None),  # 10
    (1.6303, 0.5, 1.65),
    (0.7029, 0.6844, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5649, None),  # 14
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
