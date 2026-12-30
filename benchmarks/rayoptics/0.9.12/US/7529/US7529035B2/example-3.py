"""Zoom lens, 8 elements, 4.4 to 12.09 mm, f/3.55 to 6.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d8, d16, d20
    1: (1.08, 5.418, 0.488, 0.497471),
    2: (2.76, 1.345, 2.882, 0.49341),
    3: (1.033, 0.4, 5.553, 0.495004),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    5: (0.0, -8.9951111e-05, 1.1825219e-05, -3.9586275e-06, 4.0470829e-07, 0.0, 0.0),
    12: (0.0, -0.036204412, 0.0013425046, 0.00084209913, -4.527829e-06, 0.0, 0.0),
    13: (0.0, -0.028813056, 0.0065696774, -0.0002889768, 0.00047934063, 0.0, 0.0),
    15: (0.0, -0.056638179, 0.0010094347, 0.0021079106, 9.7603176e-05, 0.0, 0.0),
    16: (0.0, -0.039790895, 0.0069130197, -0.00021312615, 4.3475116e-05, 0.0, 0.0),
    17: (0.0, -0.0044005716, 0.0014126293, -1.1386831e-05, -2.1513702e-05, 0.0, 0.0),
    18: (0.0, 0.005227818, 0.0017967416, -0.00018334812, 3.2896371e-05, -6.5852086e-06, 4.0258351e-07),
}  # fmt: skip


def rows(d4, d8, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (20.499, 0.5, 1.883),  # 1
        (7.519, 1.0, None),
        (0.0, 4.88, 1.90366),
        (0.0, d4, None),
        (-6.388, 0.5, 1.7725),  # 5
        (7.99, 0.01, 1.514),
        (7.99, 1.033, 1.90366),
        (-17.207, d8, None),
        (0.0, 0.0, None),
        (2.428, 1.586, 1.497),  # 10
        (-7.354, 0.363, None),
        (-34.785, 0.7, 1.6355),
        (8.201, 0.477, None),
        (0.0, 2.668, None),
        (-4.52, 0.7, 1.53048),  # 15
        (19.118, d16, None),
        (-6.659, 1.299, 1.6028),
        (-3.136, 0.2, None),
        (0.0, 0.5, 1.5168),
        (0.0, d20, None),  # 20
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
