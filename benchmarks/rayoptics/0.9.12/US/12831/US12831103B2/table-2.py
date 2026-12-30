"""Zoom lens, 16 elements, 20.61 to 48.39 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d10, d14, d17, d24
    1: (23.75, 5.04, 2.6, 11.66, 12.78),
    2: (7.98, 10.63, 12.78, 6.3, 18.14),
    3: (2.59, 5.84, 22.96, 1.05, 23.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, 2.3915e-07, 2.26158e-09, -6.8317e-11, 0.0, 0.0),
    23: (0.0, -8.6588e-06, -1.40706e-07, 8.04703e-10, 0.0, 0.0),
    24: (-2.07769, 3.72658e-05, -1.22272e-07, 6.54331e-10, -7.63019e-13, 2.70504e-15),
}  # fmt: skip


def rows(d7, d10, d14, d17, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (45.404, 1.5, 2.001),  # 1
        (19.584, 7.3, None),
        (198.185, 1.3, 1.59282),
        (39.571, 3.87, None),
        (-113.867, 1.2, 1.497),  # 5
        (24.514, 5.38, 1.91082),
        (95.965, d7, None),
        (-76.671, 1.0, 1.85478),
        (84.843, 4.45, 1.8515),
        (-41.739, d10, None),  # 10
        (25.047, 1.0, 1.83481),
        (15.346, 8.52, 1.59522),
        (-99.784, 1.03, None),
        (0.0, d14, None),
        (-35.351, 0.8, 1.804),  # 15
        (31.393, 1.99, 1.92286),
        (165.712, d17, None),
        (-1029.479, 2.83, 1.497),
        (-25.457, 0.15, None),
        (17.37, 1.2, 1.91082),  # 20
        (13.009, 8.31, 1.497),
        (-36.445, 0.84, None),
        (-69.71, 2.0, 1.854),
        (26.62, d24, None),
        (-422.142, 7.4, 1.48749),  # 25
        (-28.946, 2.42, None),
        (-59.052, 1.0, 1.98612),
        (-201.43, 12.18, None),  # 28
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
