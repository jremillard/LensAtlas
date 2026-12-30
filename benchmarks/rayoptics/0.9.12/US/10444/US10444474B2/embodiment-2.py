"""Wide-angle lens, 9 elements, 6.376 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (50.0, 8.745338e-06, -3.776418e-08, 9.650521e-11, -8.234251e-14),
    2: (-0.4007026, 4.480147e-05, -1.721456e-08, 4.17081e-09, -9.46055e-11),
    3: (-0.3689479, -7.353891e-05, -1.054626e-06, -1.640488e-08, -8.438237e-11),
    4: (0.5210603, 0.0002637359, -3.804444e-06, 3.077317e-08, -1.539478e-10),
    6: (0.0355924, -0.0001821115, 8.96953e-07, -2.359672e-08, 1.403294e-09),
    7: (-7.591468, -0.0008465862, 9.176486e-06, -4.634651e-08, 6.216642e-10),
    8: (0.03573161, 0.0006983037, -1.260809e-05, 1.372702e-07, 2.00886e-10),
    9: (-41.04538, -0.0006559872, 2.037929e-06, 2.811369e-08, 7.477176e-10),
    10: (-50.0, -0.0001243135, 3.920058e-06, 1.4852e-07, 2.015974e-09),
    11: (-4.604627, 0.0003982165, -2.778222e-06, 1.185545e-07, 4.349302e-09),
    12: (-50.0, -0.0005218646, -5.099145e-06, 1.929204e-07, -5.270665e-09),
    13: (-49.91656, 0.0003107251, 8.339285e-06, -1.937994e-07, -3.252633e-09),
    14: (-7.206758, 0.0004497917, -1.374238e-05, 1.340484e-07, 3.920312e-09),
    15: (-7.069013, -0.001065016, 2.020802e-05, -9.454363e-07, 1.946195e-08),
    16: (-50.0, -0.0005344279, -8.414056e-06, 2.234396e-08, -1.657816e-09),
    17: (6.618714, 2.287351e-05, -3.150623e-07, 5.208044e-07, -6.182816e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1158.176318, 6.332, 1.565),  # 1
    (7.617712959, 19.118, None),
    (13.37024126, 6.256, 1.565),
    (-13.69509741, -0.632, None),
    (0.0, 1.027, None),  # 5
    (15.5909139, 3.306, 1.565),
    (36.12772478, 1.367, None),
    (-10.15029831, 0.566, 1.661),
    (69.91832335, 0.353, None),
    (-14.71547398, 0.91, 1.565),  # 10
    (-8.379458163, 0.05, None),
    (136.4586744, 0.774, 1.661),
    (17.86369798, 0.05, None),
    (6.433934702, 3.051, 1.565),
    (18.12431707, 1.627, None),  # 15
    (30.67967561, 0.525, 1.661),
    (39.61629946, 1.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 3.625, None),
    (0.0, -0.008, None),  # 20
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
