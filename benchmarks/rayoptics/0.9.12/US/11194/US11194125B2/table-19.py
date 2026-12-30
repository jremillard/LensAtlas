"""Miniature camera lens, 3 elements, 4.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1987, 0.0069669, -0.0054172, 0.09851, -0.31669, 0.57546, -0.51187, 0.18913, 0.0, 0.0),
    2: (7.9914, -0.0016236, 0.011014, -0.13186, 0.38565, -0.63021, 0.50268, -0.16002, 0.0, 0.0),
    3: (50.0, -0.32833, -0.0606, -3.6752, 10.216, 163.59, -2061.7, 9972.5, -23013.0, 20915.0),
    4: (-39.8432, 0.57321, -2.3752, 7.303, -2.0133, -133.03, 756.92, -2087.9, 2993.3, -1776.4),
    5: (-99.0, -0.064829, 0.0074466, 0.55089, -1.856, 3.802, -5.0604, 4.0427, -1.7219, 0.29596),
    6: (-11.3624, -0.15443, 0.044545, -0.14403, 0.54358, -1.2133, 1.6117, -1.2748, 0.5463, -0.096715),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.0577, 0.6698, 1.53),  # 1
    (3.2937, 0.8261, None),
    (109.1388, 0.24, 1.62),
    (1.9937, 0.4977, None),
    (19.2516, 0.4205, 1.53),  # 5
    (11.9956, 0.4359, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4043, None),  # 8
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
