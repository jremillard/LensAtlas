"""Miniature camera lens, 5 elements, 4.475 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.5475464, 0.0, 0.01512196, 0.0, -0.001019059, 0.0, 0.0002553857, 0.0, -1.770342e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.3942005, 0.0, 0.01401337, 0.0, 0.001205417, 0.0, -0.0002961151, 0.0, 0.0001179138, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.3669158, -0.003989033, 0.004485759, -0.002359619, 0.005055768, 0.003211784, -0.01248462, 0.0002446631, 0.01570171, -0.0005662444, -0.01067985, 0.0001846282, 0.00380631, 0.0002869195, -0.0007279749),
    4: (8.99999999993e-06, -0.01036098, 0.003795828, -0.01654604, 0.000414053, 0.00563747, 0.004074057, 0.0004048715, -0.001479371, 0.0005253782, -0.0002656237, -0.001287676, -0.001245971, 0.001247911, 0.0),
    6: (-0.97678998, 0.0, -0.02305119, 0.0, 0.06084893, 0.0, -0.02890564, 0.0, -0.003908266, 0.0, 0.01206688, 0.0, 0.02678633, 0.0, -0.04275287),
    7: (-1.082009, 0.0, -0.06996177, 0.0, 0.1632452, 0.0, -0.103035, 0.0, 0.08084621, 0.0, -0.02733276, 0.0, -0.002171783, 0.0, 0.006320633),
    8: (-0.3590776, 0.0, -0.1703892, 0.0, 0.07547818, 0.0, -0.04163347, 0.0, 0.003527204, 0.0, 0.002228679, 0.0, 0.0005739936, 0.0, 0.0009368504),
    9: (-0.98480711, 0.0, -0.05822724, 0.0, -0.01586336, 0.0, 0.01135342, 0.0, -0.004223089, 0.0, -0.001861781, 0.0, 0.0004955916, 0.0, 0.0001053079),
    10: (-21.5003, 0.0, -0.14556, 0.0, 0.05142328, 0.0, -0.001183847, 0.0, -0.004945904, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-29.10203, 0.0, -0.08627565, 0.0, 0.01435262, 0.0, -0.0005465677, 0.0, -0.0003291515, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.6545, 0.5, 1.9),  # 1
    (-8.3055, 0.2, None),
    (1.4919, 1.429, 1.4714),
    (6050.1946, 0.261, None),
    (0.0, 0.342, None),  # 5
    (-1.8508, 0.447, 1.6317),
    (-3.2566, 0.237, None),
    (3.2813, 0.545, 1.5311),
    (4.9839, 0.55, None),
    (-18.0921, 0.495, 1.5311),  # 10
    (3.3125, 0.5, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.079, None),  # 13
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
