"""Camera lens, 8 elements, 30.15 to 23.19 mm, f/2.88 to 4.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d14
    1: (1e10, 2.05, 22.65),
    2: (50.583, 8.51, 16.19),
    3: (20.007, 16.53, 8.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.09049e-05, -1.12291e-06, 1.26085e-08, -5.71221e-11),
    2: (-5.848, 0.000346807, -4.72057e-06, 4.81395e-08, -2.27218e-10),
    11: (0.0, -3.11921e-05, -1.51884e-07, 4.65354e-09, -8.02115e-11),
    12: (0.0, 4.76339e-05, 2.40882e-08, 1.98303e-09, -5.66114e-11),
    13: (0.0, -5.31299e-05, 1.80243e-06, -3.24793e-08, 2.0988e-10),
    14: (0.0, -5.57847e-05, 1.53899e-06, -2.97334e-08, 1.99682e-10),
}  # fmt: skip


def rows(d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-173.886, 1.2, 1.58313),  # 1
        (12.854, 3.74, None),
        (23.4, 4.01, 1.801),
        (-32.207, 0.1, None),
        (-132.018, 1.2, 1.83481),  # 5
        (99.253, 5.71, None),
        (0.0, 6.59, None),
        (-10.677, 1.0, 1.7552),
        (-5097.48, 3.84, 1.717),
        (-14.881, 0.1, None),  # 10
        (27.044, 5.44, 1.497),
        (-15.287, d12, None),
        (63760.671, 1.0, 1.51633),
        (16.139, d14, None),
        (-1085.584, 3.12, 1.881),  # 15
        (-41.841, 16.1, None),
        (0.0, 6.08, 1.51633),
        (0.0, 0.75, None),  # 18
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
