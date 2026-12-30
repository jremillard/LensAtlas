"""Zoom lens, 13 elements, 16.61 to 78.21 mm, f/2.07 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.83  # no value depends on it

POSITIONS = {  # d5, d11, d20, d23, d25
    1: (2.15, 22.55, 2.62, 7.41, 14.812097),
    2: (14.73, 7.13, 7.07, 4.14, 27.132525),
    3: (26.99, 1.16, 16.13, 1.96, 26.151358),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.646132, 2.37777e-05, 6.99525e-08, 1.7453e-10, 0.0),
    17: (1.62306, 7.24456e-05, 5.40826e-07, -1.74497e-09, 5.2814e-11),
    24: (0.0, -3.46423e-05, 3.25939e-08, -1.6235e-10, 5.24958e-13),
}  # fmt: skip


def rows(d5, d11, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (65.228, 2.0, 1.94595),  # 1
        (47.456, 5.17, 1.6968),
        (88.16, 0.15, None),
        (41.871, 4.94, 1.6968),
        (142.283, d5, None),  # 5
        (142.378, 1.2, 1.883),
        (13.179, 6.05, None),
        (-47.464, 0.9, 1.883),
        (35.446, 0.87, None),
        (28.835, 2.9, 1.94595),  # 10
        (1740.64, d11, None),
        (15.453, 5.04, 1.7725),
        (72.432, 2.84, None),
        (123.084, 2.65, 1.59282),
        (-45.869, 0.12, None),  # 15
        (-69.44, 0.7, 1.84666),
        (25.116, 0.07, None),
        (17.263, 3.62, 1.59282),
        (-87.337, 1.16, None),
        (0.0, d20, None),  # 20
        (349.729, 0.7, 1.6935),
        (17.4, 2.27, 1.71736),
        (25.276, d23, None),
        (19.082, 4.93, 1.48749),
        (78.743, d25, None),  # 25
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
