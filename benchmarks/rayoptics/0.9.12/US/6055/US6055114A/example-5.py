"""Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20, d30
    1: (1.5, 6.4854, 46.4172, 28.6418, 38.0),
    2: (24.7479, 10.902, 19.1023, 10.292, 63.4464),
    3: (46.6978, 11.9019, 8.2148, 4.0519, 71.4325),
    4: (54.5403, 12.6781, 1.75, 1.1, 72.2311),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-10.0, 7.00492e-07, -1.14589e-09, 1.86951e-12, -1.13237e-15),
    21: (0.13, -4.86747e-06, -2.40966e-09, -7.06837e-13, -5.58542e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (142.508, 1.5, 1.84666),  # 1
        (80.2558, 1.0, None),
        (78.7991, 10.9, 1.603),
        (-545.8065, 0.1, None),
        (76.2358, 4.9, 1.6779),  # 5
        (156.1563, d6, None),
        (283.665, 1.2, 1.7945),
        (31.9413, 6.9, None),
        (-484.3823, 0.9, 1.835),
        (51.0355, 4.2, 1.84666),  # 10
        (0.0, d11, None),
        (-50.5493, 1.0, 1.6516),
        (49.4874, 3.5, 1.84666),
        (207.776, d14, None),
        (0.0, 0.7, None),  # 15
        (76.9503, 3.4, 1.618),
        (-1359.3209, 0.1, None),
        (62.7412, 7.2, 1.49782),
        (-56.8763, 1.0, 1.834),
        (-1509.2003, d20, None),  # 20
        (77.6758, 3.55, 1.7433),
        (-197.2597, 9.7, None),
        (90.5823, 9.4, 1.49782),
        (-40.3677, 0.1, None),
        (221.5655, 1.0, 1.80518),  # 25
        (29.1464, 7.05, None),
        (88.1519, 3.6, 1.84666),
        (-208.3678, 3.8, None),
        (-45.5235, 1.0, 1.8042),
        (-83.037, d30, None),  # 30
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
