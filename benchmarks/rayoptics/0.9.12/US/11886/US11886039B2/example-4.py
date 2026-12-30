"""Miniature camera lens, 6 elements, 3.55 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.0045, 0.073321, -0.36423, 1.044, -1.7462, 1.5398, -0.64253, 0.0, 0.0),
    3: (0.0, -0.17355, 0.14567, 0.93076, -5.0465, 13.589, -22.593, 21.555, -8.9596, 0.0),
    4: (0.0, -0.15038, 0.54654, 0.27515, -4.686, 14.64, -25.2, 25.036, -10.874, 0.0),
    5: (0.0, -0.0123, 0.36608, 1.5476, -13.306, 48.054, -97.27, 107.38, -48.97, 0.0),
    6: (0.0, -0.32221, -0.02295, 3.7669, -32.295, 130.54, -292.13, 346.66, -175.58, 9.673),
    7: (0.0, -0.2819, 0.045036, 1.6217, -9.9876, 28.706, -45.439, 38.251, -13.031, 0.0),
    8: (87.2216, -0.22353, 0.077497, 0.76465, -2.9713, 6.3319, -7.8353, 5.5704, -2.1196, 0.33589),
    9: (-0.7093, -0.24112, 0.023427, 0.63391, -1.8355, 3.1419, -3.0357, 1.6183, -0.44686, 0.050076),
    10: (-50.4493, 0.11462, -0.40166, 0.3304, -0.14451, -0.02649, 0.062546, -0.02718, 0.005058, -0.00036),
    11: (95.0, 0.13545, -0.23856, 0.01947, 0.18897, -0.2199, 0.12393, -0.03812, 0.006092, -0.0004),
    12: (-1.3536, -0.01921, -0.00738, 0.006761, 0.010875, -0.00886, 0.002793, -0.00046, 3.84e-05, -1.3e-06),
    13: (-29.5355, -0.14142, 0.0911, -0.05466, 0.026391, -0.00849, 0.00165, -0.00018, 1.08e-05, -2.5e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3419, None),  # 1
    (1.2221, 0.5707, 1.55),
    (5.0658, 0.0494, None),
    (-2719.9, 0.2, 1.68),
    (5.0174, 0.2097, None),  # 5
    (8.2712, 0.193, 1.65),
    (7.5193, 0.2178, None),
    (-11.4739, 0.3121, 1.55),
    (-5.7273, 0.4385, None),
    (3.3113, 0.3864, 1.62),  # 10
    (-1000.0, 0.4712, None),
    (-1.5533, 0.3739, 1.54),
    (8.4165, 0.1753, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.29, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
