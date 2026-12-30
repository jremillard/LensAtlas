"""Miniature camera lens, 4 elements, 1.09 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.054  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-41.607, -0.59333, 88.565, -3727.6, 68396.0, -654090.0, 2516900.0),
    3: (1.0694, -0.8409, -57.592, 1382.6, -17025.0, 99661.0, -211920.0),
    4: (-0.60472, -2.8862, 47.909, 585.31, -14020.0, 103170.0, -247500.0),
    5: (0.0067461, -1.9794, 26.77, -46.763, -550.32, 3079.6, -4107.2),
    6: (-337.66, 1.9909, -15.468, 41.606, 44.807, -633.33, 1176.7),
    7: (-7.5351, 2.0931, -12.634, 9.2746, 195.41, -693.95, 739.69),
    8: (-4.7683, -0.66579, -4.499, -1.8673, 78.209, -205.36, 162.58),
    9: (-5.1773, -0.2241, -4.8883, 18.897, -34.3, 30.355, -10.842),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.003, None),  # 1
    (1.308, 0.358, 1.54),
    (-0.66, 0.126, None),
    (-0.299, 0.173, 1.66),
    (-0.571, 0.027, None),  # 5
    (-3.003, 0.264, 1.54),
    (-0.52, 0.027, None),
    (0.592, 0.178, 1.66),
    (0.366, 0.355, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.1, None),  # 11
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
