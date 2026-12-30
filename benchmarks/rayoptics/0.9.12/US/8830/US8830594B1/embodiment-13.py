"""Miniature camera lens, 6 elements, 3.21 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.32369, -0.029816, -0.046453, 0.35134, -1.2217, 1.6808, -0.98323, 0.0),
    2: (-33.014, -0.12661, -0.0018818, -0.01909, -0.25812, 0.31945, -0.30678, 0.0),
    4: (-2.2862, -0.22429, -0.3671, 1.3986, -3.6262, 4.1684, -2.1307, 0.0),
    5: (-2.965, -0.082795, -0.32066, 0.37469, -0.49542, 0.3066, -0.10915, 0.0),
    6: (-50.0, -0.076276, 0.11291, -0.55344, 0.67282, -0.55056, 0.17098, 0.0),
    7: (-2.2371, -0.14585, 0.041876, 0.045166, -0.19128, 0.10973, -0.001616, 0.0),
    8: (-1.4784, 0.12768, -0.21022, 0.43008, -0.44507, 0.26851, -0.069377, 0.0),
    9: (-1.0308, -0.063785, 0.13933, -0.11875, 0.11084, -0.049706, 0.0079748, 0.0),
    10: (-11.104, 0.093463, -0.13403, 0.061669, -0.012108, -0.0018768, 0.0014852, -0.00021612),
    11: (-2.9042, 0.19215, -0.22691, 0.11744, -0.036091, 0.0065417, -0.0005942, 1.6736e-05),
    12: (-2.8445, -0.19279, 0.067919, -0.010788, 0.00085287, -3.7098e-05, 2.7931e-06, -2.0701e-07),
    13: (-3.3154, -0.13123, 0.05545, -0.014629, 0.0024698, -0.0002577, 1.5502e-05, -4.2195e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.137, 0.352, 1.53),  # 1
    (3.23, 0.05, None),
    (0.0, 0.102, None),
    (1.66, 0.312, 1.544),
    (2.183, 0.237, None),  # 5
    (-90.781, 0.55, 1.514),
    (-1.608, 0.16, None),
    (-0.683, 0.448, 1.634),
    (-1.586, 0.03, None),
    (2.024, 0.588, 1.544),  # 10
    (13.863, 0.056, None),
    (1.231, 0.574, 1.535),
    (1.059, 0.8, None),
    (0.0, 0.175, 1.517),
    (0.0, 0.413, None),  # 15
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
