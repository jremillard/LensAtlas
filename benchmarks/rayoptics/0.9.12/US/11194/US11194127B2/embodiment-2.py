"""Wide-angle lens, 6 elements, 1.82 mm, f/2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.07975, 0.13703, -0.056278, 0.02126, -0.0056311, 0.00096405, -9.3491e-05, 3.8879e-06),
    2: (-90.0, 0.14488, 0.26053, -0.73392, 1.1878, -0.95772, 0.33149, 0.0),
    3: (-0.54669, -0.030275, 0.28305, -0.43159, 0.1762, 0.0, 0.0, 0.0),
    4: (-44.843, 0.19148, 0.1136, -0.731, 0.71989, 0.0, 0.0, 0.0),
    6: (23.575, -0.093754, -0.31824, 0.21695, -2.4833, 0.0, 0.0, 0.0),
    7: (0.11082, -0.20388, 2.0903, -10.596, 33.593, -69.516, 79.045, -38.315),
    8: (-0.58085, -0.60924, 2.0708, -7.0148, 15.789, -22.23, 16.081, -4.4115),
    9: (-1.4865, -0.42104, 0.87347, -1.6685, 2.4759, -2.5056, 1.4525, -0.35358),
    10: (1.5222, 0.14602, -0.2004, 0.35395, -0.38121, 0.24531, -0.084315, 0.012002),
    11: (-1.6321, 0.36808, -0.70827, 0.70108, -0.36792, 0.11022, -0.018301, 0.0013282),
    12: (-45.93, -0.11214, -0.10364, 0.097793, -0.030794, 0.0046628, -0.00032976, 7.719e-06),
    13: (-5.0384, -0.15285, 0.087878, -0.039413, 0.011568, -0.002103, 0.00021266, -8.9904e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.56, 0.877, 1.544),  # 1
    (-88.329, 0.307, None),
    (2.535, 0.301, 1.68),
    (2.883, 0.367, None),
    (0.0, -0.023, None),  # 5
    (3.276, 0.717, 1.544),
    (-1.124, 0.049, None),
    (3.966, 0.25, 1.68),
    (1.681, 0.616, None),
    (-2.369, 0.815, 1.544),  # 10
    (-0.676, 0.03, None),
    (1.361, 0.34, 1.582),
    (0.508, 0.5, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.187, None),  # 15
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
