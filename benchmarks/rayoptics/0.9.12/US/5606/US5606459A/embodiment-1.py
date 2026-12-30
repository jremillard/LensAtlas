"""Zoom lens, 15 elements, 24.702 to 107.004 mm, f/3.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d23, d25
    1: (1.2, 2.3658, 16.1207, 11.6342, 2.0064, 37.99864),
    2: (14.0258, 5.2196, 7.125, 6.5811, 3.4616, 60.19268),
    3: (31.8884, 4.3529, 2.5471, 3.7159, 5.3233, 73.46787),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.181e-05, -7.03e-09, -1.02e-10, 2.891e-13),
}  # fmt: skip


def rows(d5, d10, d13, d18, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (100.167, 1.7, 1.80458),  # 1
        (50.917, 9.5, 1.5186),
        (-50919.199, 0.1, None),
        (46.295, 5.5, 1.7481),
        (111.67, d5, None),  # 5
        (291.734, 1.3, 1.78797),
        (14.339, 5.0, None),
        (-911.74, 2.0, 1.78797),
        (16.815, 4.4, 1.64831),
        (-64.186, d10, None),  # 10
        (-24.775, 1.3, 1.7481),
        (29.316, 2.6, 1.80458),
        (-135.743, d13, None),
        (44.43, 3.5, 1.51835),
        (-40.585, 0.1, None),  # 15
        (25.006, 5.0, 1.51454),
        (-27.537, 1.5, 1.80384),
        (196.54, d18, None),
        (45.381, 4.0, 1.5168),
        (-40.087, 0.5, None),  # 20
        (-721.357, 2.1, 1.79504),
        (14.841, 8.0, 1.61293),
        (-33.726, d23, None),
        (-16.321, 1.5, 1.78797),
        (-28.703, d25, None),  # 25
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
