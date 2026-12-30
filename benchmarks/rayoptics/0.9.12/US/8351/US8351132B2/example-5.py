"""Miniature camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.717, 0.00541868, 0.000711784, 0.00631601, -0.0157879, 0.0, 0.0),
    3: (1.447, -0.0582913, -0.031797, 0.00434054, 0.0023357, 0.0, 0.0),
    4: (-0.013, -0.0659541, -0.0274697, -0.00329402, 0.0253063, 0.0, 0.0),
    5: (0.568, 0.0104789, -0.012699, -0.00440329, 0.0210703, -0.00500015, 0.0),
    6: (9.279, 0.0204861, 0.0150804, -0.0157867, 0.00910052, -0.00166094, 0.0),
    7: (0.418, -0.0222894, -0.010951, 0.0, 0.0, 0.0, 0.0),
    8: (-3.758, -0.028459, -0.00251788, 0.0142327, -0.00383965, 2.13172e-05, 0.0),
    9: (0.0, -0.0512228, 0.00195939, 0.00364575, -0.000541573, 4.33386e-06, 0.0),
    10: (-9.213, -0.0609156, 0.0143598, -0.00333029, 0.000302825, -3.58157e-06, -1e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.24, None),  # 1
    (1.788, 1.03, 1.53367),
    (-8.947, 0.05, None),
    (37.841, 0.35, 1.6142),
    (2.962, 0.62, None),  # 5
    (-3.561, 0.29, 1.617),
    (-4.294, 0.6, 1.524),
    (-0.974, 0.1, None),
    (-21.383, 0.52, 1.53367),
    (1.192, 0.6, None),  # 10
    (0.0, 0.3, 1.51633),
    (0.0, 0.59, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
