"""Zoom lens, 14 elements, 24.704 to 102.003 mm, f/3.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d12, d17, d22, d24
    1: (1.3779, 1.6387, 20.0988, 13.3223, 2.7102, 37.9395),
    2: (13.8507, 5.5477, 7.7744, 8.3786, 4.1303, 62.18338),
    3: (36.5549, 3.5501, 2.8625, 5.4221, 6.0872, 75.58818),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.261e-05, -4.342e-09, -6.459e-11, 1.397e-13),
}  # fmt: skip


def rows(d5, d9, d12, d17, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (87.117, 1.3, 1.80458),  # 1
        (54.759, 7.0, 1.5186),
        (0.0, 0.1, None),
        (57.233, 3.8, 1.56384),
        (130.143, d5, None),  # 5
        (-785.211, 1.3, 1.78797),
        (15.995, 6.0, None),
        (-206.702, 3.5, 1.60137),
        (-38.849, d9, None),
        (-26.086, 1.3, 1.7481),  # 10
        (25.438, 2.9, 1.80458),
        (-216.355, d12, None),
        (59.344, 3.5, 1.51835),
        (-53.229, 0.1, None),
        (27.608, 7.0, 1.51435),  # 15
        (-26.108, 2.0, 1.80384),
        (121.415, d17, None),
        (44.891, 4.5, 1.5168),
        (-38.478, 2.5, None),
        (128.046, 2.1, 1.79504),  # 20
        (16.039, 7.3, 1.61293),
        (-51.248, d22, None),
        (-18.758, 1.5, 1.77279),
        (-32.036, d24, None),  # 24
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
