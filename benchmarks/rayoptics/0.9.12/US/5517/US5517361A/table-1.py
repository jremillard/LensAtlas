"""Zoom lens, 17 elements, 35.989 to 102 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d31
    1: (2.806, 15.732, 12.607, 38.0),
    2: (14.757, 8.124, 8.264, 46.853),
    3: (25.543, 1.007, 4.595, 53.956),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (13.43, 3.417e-06, 1.153e-09, -2.617e-11, 1.721e-13),
    30: (-23.32, -2.269e-06, 5.027e-09, -4.432e-11, 1.145e-13),
}  # fmt: skip


def rows(d5, d14, d21, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (117.645, 2.5, 1.84666),  # 1
        (59.517, 10.5, 1.64),
        (-376.387, 0.1, None),
        (37.183, 6.0, 1.64),
        (59.992, d5, None),  # 5
        (87.405, 1.5, 1.713),
        (19.864, 6.75, None),
        (-32.164, 1.6, 1.84042),
        (21.087, 4.1, 1.64831),
        (81.007, 0.1, None),  # 10
        (46.411, 6.5, 1.80458),
        (-25.3, 0.3, None),
        (-23.516, 1.6, 1.90265),
        (-138.684, d14, None),
        (0.0, 1.0, None),  # 15
        (67.493, 10.0, 1.5168),
        (-23.192, 1.6, 1.79631),
        (-65.46, 0.1, None),
        (46.891, 9.0, 1.5168),
        (-37.923, 1.6, 1.90265),  # 20
        (-117.581, d21, None),
        (88.737, 11.0, 1.713),
        (-26.113, 2.0, 1.79631),
        (-52.107, 0.0, None),
        (0.0, 0.1, None),  # 25
        (35.965, 6.0, 1.62041),
        (7948.096, 5.0, None),
        (-49.252, 2.0, 1.84042),
        (38.984, 4.0, None),
        (79.307, 3.6, 1.5168),  # 30
        (-817.793, d31, None),  # 31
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
