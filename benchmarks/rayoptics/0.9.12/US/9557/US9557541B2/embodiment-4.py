"""Zoom lens, 13 elements, 3.605 to 101.927 mm, f/1.47 to 3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.18  # no value depends on it

POSITIONS = {  # d7, d14, d20, d23
    1: (0.65, 28.454, 9.434, 5.42),
    2: (23.034, 6.07, 3.216, 11.638),
    3: (27.182, 1.923, 11.927, 2.927),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -8.48e-05, -8.63e-08, -3.89e-09, 7.69e-12),
    21: (0.0, -6.72e-05, -1.2e-06, 1.2e-07, -2.86e-09),
}  # fmt: skip


def rows(d7, d14, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (100.456, 1.4, 1.8),  # 1
        (34.99, 7.27, 1.497),
        (-688.313, 0.2, None),
        (38.585, 4.5, 1.497),
        (229.88, 0.15, None),  # 5
        (30.028, 3.5, 1.6968),
        (82.507, d7, None),
        (57.351, 0.8, 1.883),
        (6.026, 3.711, None),
        (-15.163, 0.6, 1.883),  # 10
        (62.603, 0.15, None),
        (15.23, 3.52, 1.84666),
        (-15.23, 0.6, 1.7725),
        (40.337, d14, None),
        (0.0, 0.35, None),  # 15
        (11.975, 3.79, 1.68997),
        (-88.107, 0.15, None),
        (14.11, 1.83, 1.58913),
        (34.296, 0.88, 1.8),
        (8.931, d20, None),  # 20
        (13.882, 4.2, 1.58913),
        (-8.093, 1.22, 1.84666),
        (-14.623, d23, None),
        (0.0, 2.41, 1.51633),
        (0.0, 2.811, None),  # 25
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
