"""Zoom lens, 10 elements, 3.8 to 11.02 mm, f/2.8 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d8, d11, d18, d24
    1: (1.302, 17.613, 0.5, 2.224, 1.189962),
    2: (2.345, 5.105, 8.035, 6.154, 1.190103),
    3: (1.2, 0.756, 7.834, 11.849, 1.190561),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00090321155, -3.2868934e-05, 8.1046767e-07, -9.5744135e-09),
    6: (0.0, 0.00062734987, -4.0992204e-05, 1.015382e-06, -1.9962695e-08),
    18: (0.0, 0.001420604, 0.00010547883, 2.7427281e-06, 0.0),
    19: (0.0, -0.00089207427, 6.8444545e-06, -5.2772806e-06, 4.7336185e-08),
    20: (0.0, 0.0010320751, -3.6561311e-05, -1.0818467e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d11, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (52.097, 0.9, 1.85),  # 1
        (12.254, 2.5, None),
        (0.0, 9.4, 1.84666),
        (0.0, d4, None),
        (-38.002, 1.4, 1.522),  # 5
        (6.643, 1.8, None),
        (10.201, 2.009, 1.67339),
        (203.867, d8, None),
        (43.33, 1.782, 1.6228),
        (-10.11, 1.5, 1.84666),  # 10
        (-17.478, d11, None),
        (0.0, 0.73, None),
        (5.497, 1.883, 1.58144),
        (46.771, 0.373, None),
        (15.807, 2.4, 1.71736),  # 15
        (-5.965, 0.01, 1.514),
        (-5.965, 1.2, 1.84506),
        (4.85, d18, None),
        (-4863.577, 2.43, 1.522),
        (-5.589, 0.6, None),  # 20
        (0.0, 1.667, 1.5168),
        (0.0, 0.556, None),
        (0.0, 0.833, 1.5168),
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
