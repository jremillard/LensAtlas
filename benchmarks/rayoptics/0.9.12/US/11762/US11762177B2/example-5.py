"""Zoom lens, 18 elements, 5.49 to 161.83 mm, f/1.65 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.27  # no value depends on it

POSITIONS = {  # d7, d15, d16, d27, d30, d33
    1: (1.0, 41.98, 14.69, 2.5, 2.85, 6.51747),
    2: (33.64, 9.35, 10.15, 7.13, 2.77, 6.505738),
    3: (40.8, 2.18, 1.4, 2.51, 16.14, 6.462262),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-1.02642, 9.20649e-05, 4.07073e-07, 3.54427e-09),
    20: (0.0, 0.000110104, -2.47915e-07, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d27, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (247.653, 1.6, 1.83481),  # 1
        (41.715, 6.04, 1.497),
        (-225.58, 0.15, None),
        (44.4, 5.27, 1.497),
        (-702.29, 0.1, None),  # 5
        (44.285, 3.67, 1.497),
        (137.49, d7, None),
        (75.853, 0.8, 1.83481),
        (9.195, 3.42, None),
        (-138.937, 0.6, 1.804),  # 10
        (40.794, 1.77, None),
        (-23.417, 0.6, 1.7725),
        (-964.114, 0.35, None),
        (30.262, 2.66, 1.95906),
        (-137.832, d15, None),  # 15
        (0.0, d16, None),
        (13.469, 5.09, 1.497),
        (76.925, 3.66, None),
        (10.337, 5.07, 1.497),
        (-173.126, 0.5, None),  # 20
        (-44.421, 0.7, 1.83481),
        (10.663, 1.0, None),
        (23.201, 0.6, 1.7725),
        (11.304, 3.84, 1.497),
        (-32.779, 0.15, None),  # 25
        (11.288, 3.21, 1.497),
        (-204.965, d27, None),
        (615.839, 1.7, 1.95906),
        (-21.722, 0.4, 1.90525),
        (10.055, d30, None),  # 30
        (13.111, 0.6, 1.84666),
        (8.645, 3.68, 1.71999),
        (-34.927, d33, None),  # 33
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
