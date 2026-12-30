"""Wide-angle lens, 6 elements, 2.98 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (3.6431, -0.016407, -0.51037, 2.1956, -5.0614, 5.4909, -2.4536),
    2: (5.5687, -0.20801, 0.2112, -0.24951, -0.51629, 0.66949, -0.34243),
    4: (-7.4098, -0.18227, 0.30807, -0.41499, -1.2805, 3.5978, -3.1115),
    5: (-8.2635, -0.10216, -0.0058104, 0.12756, -0.87987, 1.2051, -0.63003),
    6: (-8.1777, -0.11035, -0.063541, 0.20024, -0.93174, 0.79581, -0.19019),
    7: (3.2111, -0.05488, -0.11469, -0.16503, 0.82499, -1.1705, 0.55937),
    8: (-1.3014, 0.71685, -3.2577, 7.2505, -8.4987, 5.0713, -1.1998),
    9: (-1.2989, 0.17133, -0.82047, 1.4903, -1.2113, 0.46641, -0.069),
    10: (-19.838, -0.055822, 0.016607, -0.042995, 0.031979, -0.011343, 0.0014497),
    11: (0.031404, 0.11127, -0.076656, 0.0022184, 0.014271, -0.0046606, 0.00050937),
    12: (-4.5648, -0.18408, -0.042432, 0.064817, -0.021092, 0.0029442, -0.00015409),
    13: (-2.4685, -0.21177, 0.098369, -0.027872, 0.0046505, -0.00041997, 1.5645e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.064, 0.332, 1.544),  # 1
    (2.52, 0.088, None),
    (0.0, 0.031, None),
    (1.898, 0.249, 1.544),
    (2.058, 0.133, None),  # 5
    (6.029, 0.63, 1.544),
    (-2.211, 0.413, None),
    (-0.555, 0.261, 1.64),
    (-1.211, 0.04, None),
    (1.701, 0.952, 1.544),  # 10
    (-1.941, 0.041, None),
    (1.232, 0.352, 1.544),
    (0.762, 0.8, None),
    (0.0, 0.25, 1.517),
    (0.0, 0.276, None),  # 15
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
