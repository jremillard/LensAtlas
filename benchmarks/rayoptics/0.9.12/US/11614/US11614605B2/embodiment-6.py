"""Infrared lens with four plastic lenses, 4 elements, 3.4 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.3151, -0.011353, -0.0011097, -0.0026549, -0.0034945, 0.00040545, 0.00040444, -0.00026816),
    3: (-0.5798, -0.036068, -0.018592, 0.0041519, -0.0050545, -0.00043381, 0.00058674, 0.00012492),
    4: (-1.0557, -0.039301, 0.041705, -0.12779, 0.13117, -0.088422, 0.033044, -0.0054752),
    5: (3.6767, -0.0044592, -0.027933, 0.0077623, -0.019283, 0.0088257, -0.00010783, -0.00054014),
    6: (-22.047, -0.021105, -0.0020722, 0.053671, -0.11175, 0.086921, -0.03203, 0.0045547),
    7: (-1.4112, 0.097568, -0.0999, 0.096277, -0.074387, 0.03511, -0.0086355, 0.00088343),
    8: (-12.975, -0.049282, -0.0056475, 0.0056999, 0.00046539, -0.00072354, 0.0001442, -9.0347e-06),
    9: (-5.2993, -0.02393, -0.0096844, 0.0079582, -0.002514, 0.00041467, -3.6082e-05, 1.3135e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.245, None),  # 1
    (2.208, 0.426, 1.62),
    (3.11, 0.406, None),
    (3.187, 0.519, 1.62),
    (8.699, 1.018, None),  # 5
    (-3.647, 0.533, 1.62),
    (-1.362, 0.066, None),
    (2.911, 0.649, 1.62),
    (1.156, 0.829, None),
    (0.0, 0.3, 1.51),  # 10
    (0.0, 0.15, None),  # 11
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
