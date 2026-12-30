"""Zoom lens, 10 elements, 36.2 to 68 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d19
    1: (39.69, 1.1, 37.796079),
    2: (17.45, 8.73, 37.792185),
    3: (2.0, 18.67, 37.807349),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 5.117e-07, -2.6068e-09, 5.6946e-13),
}  # fmt: skip


def rows(d7, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (69.146, 2.0, 1.79952),  # 1
        (25.46, 8.87, None),
        (7165.208, 1.9, 1.7725),
        (129.006, 0.35, None),
        (36.743, 4.33, 1.80518),  # 5
        (66.512, 0.2, 1.58921),
        (66.512, d7, None),
        (38.773, 4.92, 1.7725),
        (-364.554, 2.7, None),
        (25.742, 4.91, 1.7725),  # 10
        (178.517, 1.19, None),
        (-154.655, 5.3, 1.80518),
        (18.497, 5.83, None),
        (215.167, 3.37, 1.58144),
        (-36.431, d15, None),  # 15
        (-71.605, 1.66, 1.60342),
        (-49.094, 0.0, None),
        (-49.094, 1.5, 1.6968),
        (-79.102, d19, None),  # 19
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
