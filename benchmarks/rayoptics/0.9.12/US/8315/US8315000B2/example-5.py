"""Miniature camera lens, 4 elements, 4.76 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-5.35382, -0.0141346, -0.00470483, -0.00390833, 0.000547657, 0.0),
    3: (1.18247, 0.000528755, 0.000694128, -0.000881405, 1.0088e-05, 0.0),
    4: (20.0, -0.0161414, 0.0101202, -0.00027252, -0.000151, 0.0),
    5: (-2.64432, -0.00636371, 0.00719814, -0.00100402, 0.000160688, 0.0),
    6: (0.52335, 0.0280399, -0.0215421, 0.00752234, -0.00126765, 0.0),
    7: (-1.55942, -0.00415677, -0.00253439, 4.1343e-05, -9.9591e-05, 4.8514e-05),
    8: (-15.8949, -0.0313455, 0.00771821, -0.00119952, 0.000115066, -4.999e-06),
    9: (-4.63267, -0.0250502, 0.00482416, -0.000646363, 4.5685e-05, -1.354e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (5.194, 1.36, 1.6935),
    (-2.879, 0.08, None),
    (217.35, 0.48, 1.80518),
    (3.208, 0.86, None),  # 5
    (-2.757, 1.22, 1.53175),
    (-1.492, 0.05, None),
    (3.542, 1.1, 1.53175),
    (1.418, 1.0, None),
    (0.0, 0.1, 1.5163),  # 10
    (0.0, 0.6, None),  # 11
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
