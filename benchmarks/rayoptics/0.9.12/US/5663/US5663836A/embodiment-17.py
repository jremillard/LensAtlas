"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (31.169, 38.6),
    2: (13.244, 51.5),
    3: (1.939, 71.7),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 7.8586e-06, -1.7455e-08, 2.281e-11),
    4: (0.0, -4.7697e-06, -3.6401e-08, -4.9533e-11),
    6: (0.0, -1.9816e-06, -3.2131e-08, 4.0585e-10),
    11: (0.0, -9.5797e-05, -4.6194e-07, -7.605e-09),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (145.369, 1.8, 1.7859),  # 1
        (16.084, 7.11, None),
        (32.961, 3.8, 1.80518),
        (84.351, d4, None),
        (0.0, 1.0, None),  # 5
        (13.648, 3.24, 1.497),
        (39.702, 0.81, None),
        (28.979, 5.03, 1.58904),
        (-34.558, 1.5, 1.78472),
        (516.174, 5.19, None),  # 10
        (-53.58, 1.8, 1.72),
        (4857.641, d12, None),  # 12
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
