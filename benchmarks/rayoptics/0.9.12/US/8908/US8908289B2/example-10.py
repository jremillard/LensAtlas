"""Miniature camera lens, 5 elements, 4.217 mm, f/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-2.0, 0.0, 0.02149502, 0.0, -0.004214317, 0.0, 0.001469815, 0.0, -0.0003711565, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.49999999999e-06, 0.0, -0.004804649, 0.0, 0.01125896, 0.0, -0.002504585, 0.0, -0.0005820203, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.92757836, -0.003552618, -0.04147051, -0.004156146, 0.01233793, 0.004576772, -0.01499988, -0.002895869, 0.01371616, -0.001328269, -0.01068527, 0.0004729615, 0.004083855, 0.0002996741, -0.0009587657),
    4: (-1.000009, -0.006727301, -0.03549669, -0.01018737, 0.005171926, 0.002941031, -0.0007971867, -0.001863023, -0.001738561, 0.001772457, 0.001159746, -0.0004567773, -0.001235446, 0.000594885, 0.0),
    6: (-0.8392571, 0.0, -0.0338374, 0.0, 0.04363461, 0.0, -0.01116101, 0.0, 0.00579142, 0.0, -0.003515978, 0.0, 0.003728751, 0.0, -0.002055259),
    7: (-0.8464293, 0.0, -0.1218655, 0.0, 0.1362438, 0.0, -0.1046258, 0.0, 0.06880621, 0.0, -0.02820218, 0.0, 0.006064083, 0.0, -0.0004319898),
    8: (-0.6068878, 0.0, -0.132251, 0.0, 0.05643289, 0.0, -0.02442652, 0.0, 0.004079053, 0.0, 0.0002697657, 0.0, -0.0001575367, 0.0, -4.205819e-06),
    9: (-0.8700095, 0.0, -0.04010819, 0.0, 0.001367051, 0.0, 0.00131565, 0.0, -0.0008187036, 0.0, -0.0003835673, 0.0, 0.000220198, 0.0, -3.450234e-05),
    10: (-5.863556, 0.0, -0.1165184, 0.0, 0.02285511, 0.0, 0.002963427, 0.0, -0.001293269, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-4.277618, 0.0, -0.0782924, 0.0, 0.01625818, 0.0, -0.001637891, 0.0, 6.743558e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-50.0435, 0.5, 1.63),  # 1
    (10.0035, 0.2, None),
    (1.9307, 1.494, 1.4714),
    (-3.9239, 0.25, None),
    (0.0, 0.252, None),  # 5
    (-2.4317, 0.984, 1.6317),
    (-9.9502, 0.362, None),
    (1.5603, 0.702, 1.5311),
    (2.2143, 0.55, None),
    (1.7423, 0.495, 1.5311),  # 10
    (1.2596, 0.5, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.311, None),  # 13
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
