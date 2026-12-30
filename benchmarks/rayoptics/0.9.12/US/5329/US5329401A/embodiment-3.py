"""Zoom lens, 13 elements, 18.4 to 27.3 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.92  # no value depends on it

POSITIONS = {  # d6, d11, d14, d23
    1: (17.323, 4.87, 8.112, 42.973953),
    2: (6.811, 7.898, 5.084, 48.58354),
    3: (2.987, 9.649, 3.333, 51.827818),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.9224e-06, -4.7558e-09, 8.2136e-12, 3.3662e-15),
}  # fmt: skip


def rows(d6, d11, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (49.794, 2.5, 1.79631),  # 1
        (17.702, 12.0, None),
        (-83.638, 2.0, 1.79668),
        (47.407, 10.7, None),
        (50.613, 3.0, 1.69911),  # 5
        (511.053, d6, None),
        (28.622, 1.5, 1.90265),
        (17.512, 5.0, 1.4645),
        (-37.213, 0.1, None),
        (28.185, 2.0, 1.51454),  # 10
        (54.221, d11, None),
        (-50.475, 2.0, 1.73038),
        (-17.366, 1.5, 1.7481),
        (90.015, d14, None),
        (21.344, 3.0, 1.51835),  # 15
        (47.51, 1.0, None),
        (25.698, 2.0, 1.80458),
        (19.106, 3.2, None),
        (-108.848, 3.5, 1.51454),
        (-24.56, 0.1, None),  # 20
        (-1489.718, 6.5, 1.60311),
        (-13.865, 1.5, 1.80458),
        (-34.842, d23, None),  # 23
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
