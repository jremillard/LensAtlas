"""Miniature camera lens, 4 elements, 4.23 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-3.29342, 0.0149176, -0.00343622, 0.000186288, -7.66727e-07, -2.03207e-07, 0.0, 0.0),
    2: (-0.978536, 0.0397373, 0.000281602, -0.00161664, 0.00026158, -0.00023732, 2.71987e-05, 0.0),
    3: (-0.880537, 0.0156457, 0.00420254, -0.00115573, 0.00106722, -0.00061799, 0.00024422, -3.06762e-05),
    4: (2.31172, 0.0035377, 0.00532488, -0.00196488, 0.00104325, -5.32378e-05, -6.5362e-05, 1.09514e-05),
    6: (-1.0, -0.164249, 0.0892677, -0.0447876, 0.0145668, -0.00997343, 0.00466106, -0.000938111),
    7: (-13.4977, -0.0809283, 0.0373626, -0.00284036, -0.00532865, 0.00202829, -3.64834e-05, -7.14048e-05),
    8: (-1.0, -0.00486129, -0.0152744, 0.0181842, -0.00501877, -0.000705078, 0.000649436, -9.96671e-05),
    9: (-0.403376, 0.011522, 0.00622065, -0.00548372, 0.00519398, -0.00206127, 0.000475093, -4.91615e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.56165, 1.091, 1.53),  # 1
    (1.05441, 1.9, None),
    (2.36183, 1.238, 1.544),
    (-5.6328, 0.193, None),
    (0.0, 0.592, None),  # 5
    (-21.6307, 0.339, 1.634),
    (2.73539, 0.115, None),
    (9.498, 0.934, 1.544),
    (-2.2098, 3.0, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.5, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.499, None),  # 13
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
