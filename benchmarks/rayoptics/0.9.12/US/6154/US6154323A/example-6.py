"""Compact zoom with a diffractive surface, 39.33 to 67.55 mm, example 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11
    1: (10.06894, 11.44),
    2: (5.89116, 24.47),
    3: (2.7, 41.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-765.481, -4.98245e-05, 2.50831e-07, -1.1157e-08, 8.92588e-11),
    2: (-4209.15, 4.31962e-07, 2.71778e-06, -4.89365e-08, 5.00637e-10),
    5: (-0.000453438, -2.56843e-08, -4.65037e-11, 4.82009e-12, -1.04845e-13),
    7: (-92.7415, -0.000155026, 9.18635e-06, -1.29538e-07, 1.48684e-09),
    8: (15.7553, 4.28426e-05, 5.61374e-08, 3.04931e-09, 1.27486e-10),
    9: (15.7347, 4.27774e-05, 5.51436e-08, 3.06281e-09, 1.27023e-10),
}  # fmt: skip


def rows(d6, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (112.18686, 2.0, 1.49241),  # 1
        (463.61547, 1.25172, None),
        (-238.87054, 10.08442, 1.51742),
        (-14.5602, 0.0, 1001.0),
        (-14.55952, 1.0, None),  # 5
        (0.0, d6, None),
        (-33.56188, 2.55867, 1.49241),
        (-37.64112, 0.0, 1001.0),
        (-37.6448, 5.19557, None),
        (-7.33628, 1.5, 1.51742),  # 10
        (-14.19033, d11, None),  # 11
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
