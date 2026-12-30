"""Zoom lens, 7 elements, 39 to 120 mm, f/5.6 to 12.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14
    1: (1.67, 13.4, 8.598319),
    2: (5.3, 7.47, 24.696991),
    3: (8.0, 1.69, 71.307572),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 8.599e-06, -1.556e-07, 0.0),
    11: (0.0, -1.447e-05, 1.655e-06, -5.578e-09),
    12: (0.0, -8.858e-05, 1.346e-06, -6.474e-09),
}  # fmt: skip


def rows(d6, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (16.139, 2.27, 1.49868),  # 1
        (32.056, 1.51, None),
        (-12.893, 1.8, 1.847),
        (-53.925, 0.6, None),
        (-98.89, 2.4, 1.54781),  # 5
        (-12.406, d6, None),
        (26.337, 3.16, 1.49824),
        (-11.661, 1.4, 1.804),
        (-25.327, 1.0, None),
        (0.0, d10, None),  # 10
        (-62.385, 2.53, 1.58547),
        (-29.045, 3.97, None),
        (-10.473, 1.5, 1.74701),
        (-49.666, d14, None),  # 14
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
