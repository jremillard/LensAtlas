"""Zoom lens, 10 elements, 3.1 to 8 mm, f/1.26 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d6, d18
    1: (16.87, 4.91, 0.5),
    2: (6.24, 2.74, 2.81),
    3: (0.5, 0.5, 6.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 4.80522e-05, 1.14454e-07, 1.26956e-08, 0.0),
    7: (0.0, -0.000159433, -1.04267e-06, 1.62384e-08, -3.67473e-10),
    8: (0.0, 0.000221594, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d6, d18):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (322.085, 0.85, 1.816),  # 1
        (8.066, 5.61, None),
        (-12.777, 0.8, 1.43875),
        (9.692, 7.0, 1.72047),
        (293.33, d5, None),  # 5
        (0.0, d6, None),
        (8.497, 3.0, 1.497),
        (-25.115, 0.3, None),
        (-45.72, 3.0, 1.497),
        (-8.636, 0.8, 1.757),  # 10
        (-13.13, 0.15, None),
        (21.441, 0.8, 1.757),
        (6.865, 0.52, None),
        (7.805, 3.5, 1.59522),
        (-11.124, 0.3, None),  # 15
        (-9.727, 0.8, 1.6134),
        (6.344, 4.5, 1.59522),
        (-20.284, d18, None),
        (0.0, 2.78, 1.51633),
        (0.0, 2.5, None),  # 20
        (0.0, 0.5, None),  # 21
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
