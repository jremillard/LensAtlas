"""Zoom lens, 23 elements, 8.284 to 176.443 mm, f/1.86 to 2.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.41  # no value depends on it

POSITIONS = {  # d12, d19, d22, d25, d31
    1: (1.0, 3.477, 64.172, 9.844, 36.43),
    2: (46.303, 6.475, 6.827, 14.57, 40.747),
    3: (61.612, 1.116, 7.559, 1.057, 43.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-0.01357009, -2.0443737e-07, 5.2113987e-10, -1.3220805e-12, 2.0695939e-15, -2.0822425e-18, 1.3462273e-21, -5.3947012e-25, 1.2172155e-28, -1.1801314e-32),
    10: (0.0, -1.9759793e-07, 4.2538645e-10, -1.0780417e-12, 1.6879171e-15, -1.7028166e-18, 1.1101349e-21, -4.5208828e-25, 1.0465917e-28, -1.0527363e-32),
    13: (0.0, -4.0111936e-07, 4.2284834e-08, -1.4832394e-09, 2.689006e-11, -2.8226533e-13, 1.7626695e-15, -6.4576452e-18, 1.2803584e-20, -1.0616712e-23),
}  # fmt: skip


def rows(d12, d19, d22, d25, d31):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-223.89709, 2.4, 1.8061),  # 1
        (181.30328, 3.947, None),
        (291.37535, 10.372, 1.437),
        (-190.48789, 0.12, None),
        (321.66326, 9.319, 1.43387),  # 5
        (-213.32289, 10.5, None),
        (190.95974, 7.001, 1.43387),
        (-1127.21143, 0.12, None),
        (166.8062, 9.109, 1.53775),
        (-676.49213, 0.8, None),  # 10
        (69.56648, 5.51, 1.72916),
        (126.52654, d12, None),
        (111.06652, 1.06, 2.00069),
        (19.42359, 5.072, None),
        (-62.07387, 0.9, 1.883),  # 15
        (73.48097, 1.374, None),
        (-165.74131, 5.604, 1.89286),
        (-16.887, 0.9, 1.90043),
        (1353.92461, d19, None),
        (69.60254, 3.793, 1.72047),  # 20
        (-45.149, 0.9, 1.883),
        (-111.03192, d22, None),
        (-32.15578, 0.91, 1.79952),
        (48.566, 3.016, 1.89286),
        (-173.74811, d25, None),  # 25
        (0.0, 2.022, None),
        (-312.8355, 3.354, 1.90043),
        (-51.28294, 0.12, None),
        (90.8339, 7.115, 1.62041),
        (-34.818, 1.0, 1.95375),  # 30
        (-149.34057, d31, None),
        (204.95892, 4.49, 1.56384),
        (-51.54583, 2.0, None),
        (46.62639, 5.683, 1.48749),
        (-68.644, 1.0, 1.95375),  # 35
        (54.64218, 1.585, None),
        (80.49234, 6.055, 1.48749),
        (-30.318, 1.0, 1.95375),
        (-73.27989, 3.496, None),
        (78.03169, 3.923, 1.6398),  # 40
        (-78.02873, 0.3, None),
        (0.0, 1.32, 1.51633),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 10.843, None),  # 45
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
