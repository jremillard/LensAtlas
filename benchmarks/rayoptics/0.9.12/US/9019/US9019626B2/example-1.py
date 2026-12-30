"""Miniature camera lens, 6 elements, 4.33 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.93272, -0.039869, 0.051337, -0.21676, 0.26458, -0.16567, -0.0060752, 0.0),
    3: (-5.327, -0.14031, 0.038775, 0.22345, -0.45296, 0.32085, -0.084438, 0.0),
    4: (-1.0, -0.16073, 0.18381, 0.20253, -0.65445, 0.65152, -0.20658, 0.0),
    5: (0.49301, -0.032046, 0.11053, 0.21538, -0.66411, 0.75688, -0.25156, 0.0),
    6: (-1.0, -0.12134, -0.30255, 0.90921, -2.0145, 2.0337, -0.70667, 0.015012),
    7: (1.0, -0.047016, -0.22807, 0.59006, -1.0313, 0.92931, -0.35019, 0.039849),
    8: (-4.4832, -0.12625, 0.2113, -0.086695, 0.018006, -0.0090861, 0.0024233, 0.0),
    9: (-1.3152, -0.043552, 0.20279, -0.38363, 0.43982, -0.25156, 0.068256, -0.0070175),
    10: (-0.99997, -0.016292, -0.056972, 0.019967, -0.0024518, 0.00012728, 2.9457e-05, 0.0),
    11: (-15.351, -0.052171, -0.043345, 0.027415, -0.0085818, 0.0024376, -0.00045205, 3.2433e-05),
    12: (-72.176, -0.072027, -0.031041, 0.030443, -0.0083737, 0.0010403, -5.2446e-05, 2.9656e-07),
    13: (-11.097, -0.0557, 0.013864, -0.0017188, -0.00030286, 0.00013307, -1.7358e-05, 8.0744e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.316, None),  # 1
    (1.557, 0.573, 1.544),
    (8.49, 0.05, None),
    (27.832, 0.24, 1.639),
    (5.118, 0.504, None),  # 5
    (12.838, 0.243, 1.544),
    (-59.099, 0.311, None),
    (-1.281, 0.515, 1.544),
    (-1.101, 0.07, None),
    (-74.465, 0.289, 1.639),  # 10
    (8.415, 0.07, None),
    (3.525, 0.852, 1.535),
    (1.918, 0.6, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.673, None),  # 15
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
