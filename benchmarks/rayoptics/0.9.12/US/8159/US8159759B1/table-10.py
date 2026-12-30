"""Zoom lens, 10 elements, 5.36 to 20.38 mm, f/1.87 to 2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.27  # no value depends on it

POSITIONS = {  # d3, d9, d17, d19, d24
    1: (0.65, 16.22, 4.59, 2.5, 0.01459),
    2: (10.38, 5.18, 5.81, 4.47, 0.01253),
    3: (16.78, 1.3, 8.36, 4.64, 0.02428),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (1.0, 0.000142657, -2.713131e-06, 2.042777e-08, -6.056474e-11),
    5: (-0.384287, 0.0002285077, 3.673567e-06, -6.905222e-08, 6.441177e-11),
    8: (-0.837898, -2.702945e-05, 7.213373e-07, -2.039381e-08, 0.0),
    9: (-316.605354, 1.109202e-05, -6.048329e-07, -1.06882e-08, 0.0),
    11: (-0.202241, -0.000191312, 2.923898e-06, -6.703731e-08, 0.0),
    12: (-0.285975, 0.0002736822, 7.561435e-07, -4.203271e-08, 0.0),
    18: (-0.400227, -0.0001255146, 2.120101e-06, -6.323708e-10, 0.0),
    19: (-0.433684, -0.000152126, 1.545545e-06, 1.759923e-09, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (32.32, 0.9, 1.946),  # 1
        (23.017, 4.06, 1.883),
        (130.576, d3, None),
        (191.465, 1.0, 1.805),
        (7.035, 4.43, None),  # 5
        (-27.034, 0.55, 1.713),
        (88.521, 0.3, None),
        (22.066, 1.66, 2.099),
        (82.712, d9, None),
        (0.0, 0.6, None),  # 10
        (7.614, 2.28, 1.74),
        (-28.07, 0.2, None),
        (8.773, 1.58, 1.497),
        (70.708, 0.48, 1.847),
        (5.481, 1.29, None),  # 15
        (-12.863, 1.37, 1.497),
        (-7.563, d17, None),
        (11.157, 1.55, 1.805),
        (20.78, d19, None),
        (0.0, 0.3, 1.517),  # 20
        (0.0, 0.8, None),
        (0.0, 0.5, 1.517),
        (0.0, 0.6, None),
        (0.0, d24, None),  # 24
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
