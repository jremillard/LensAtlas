"""Zoom lens, 14 elements, 24.5 to 48.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d17, d26
    1: (31.4924, 1.224, 13.3568, 37.9905),
    2: (14.205, 9.3427, 8.8167, 41.1789),
    3: (1.9212, 17.5804, 3.6965, 47.5341),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3627, -3.676e-06, -5.496e-09, 3.604e-12, -1.068e-14),
}  # fmt: skip


def rows(d6, d11, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (213.0216, 1.7, 1.77279),  # 1
        (23.2585, 11.003, None),
        (496.4966, 3.0, 1.6968),
        (249.9164, 0.1, None),
        (41.3034, 4.591, 1.86074),  # 5
        (65.5133, d6, None),
        (71.2235, 1.5, 1.84666),
        (26.5288, 7.545, 1.5168),
        (-195.8696, 0.1, None),
        (44.1757, 5.492, 1.77279),  # 10
        (-237.0751, d11, None),
        (0.0, 3.0, None),
        (-40.1526, 1.7, 1.744),
        (131.1518, 1.0, None),
        (42.9285, 4.98, 1.80458),  # 15
        (-70.9154, 1.7, 1.717),
        (41.7347, d17, None),
        (-208.1704, 5.0, 1.744),
        (-33.1322, 0.1, None),
        (101.9474, 4.635, 1.76684),  # 20
        (-178.5845, 2.341, None),
        (-56.7435, 1.5, 1.79504),
        (-78.0953, 0.1, None),
        (104.7901, 8.509, 1.62041),
        (-26.0195, 1.7, 1.86074),  # 25
        (1232.879, d26, None),  # 26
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
