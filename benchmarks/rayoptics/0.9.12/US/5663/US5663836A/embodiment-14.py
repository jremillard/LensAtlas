"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (32.167, 32.6),
    2: (13.825, 43.8),
    3: (2.257, 61.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2396, 1.5701e-06, 4.9298e-09, -8.2827e-11, 0.0),
    6: (0.0, 6.0138e-07, 3.6793e-08, 7.2518e-11, 1.3366e-11),
    11: (0.0, -0.0001199, -7.1125e-07, -1.7743e-08, 0.0),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (88.028, 1.8, 1.795),  # 1
        (16.547, 7.07, None),
        (24.093, 3.8, 1.7847),
        (39.821, d4, None),
        (0.0, 1.0, None),  # 5
        (12.815, 4.53, 1.58267),
        (-19.574, 1.5, 1.7618),
        (112.0, 1.68, None),
        (63.236, 6.1, 1.60311),
        (-40.259, 3.59, None),  # 10
        (-16.931, 1.8, 1.72916),
        (-96.388, d12, None),  # 12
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
