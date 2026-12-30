"""Zoom lens, 7 elements, 39.9006 to 123.5027 mm, f/5.75 to 11.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (1.8284, 13.5003, 11.174),
    2: (6.3386, 7.0141, 30.134),
    3: (14.0438, 0.9, 57.5576),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-5.0, -0.00013843, 3.5389e-06, -1.8648e-07, 4.839e-09),
    10: (6.8116, 5.2068e-05, 6.4858e-07, -2.1377e-08, 1.8295e-10),
    11: (6.6, -4.3957e-06, 1.1262e-06, -3.0775e-08, 1.4259e-10),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (23.1391, 2.9, 1.497),  # 1
        (-42.548, 0.8, 1.6727),
        (-146.3675, d3, None),
        (-16.2509, 1.35, 1.83481),
        (33.014, 1.65, 1.62004),  # 5
        (-45.898, 2.85, None),
        (0.0, 1.0, None),
        (26.653, 2.1, 1.5145),
        (-14.3813, d9, None),
        (-91.5327, 2.3, 1.68893),  # 10
        (-27.0, 3.55, None),
        (-9.3994, 1.0, 1.804),
        (-63.6912, d13, None),  # 13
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
