"""Zoom lens, 7 elements, 9 to 54 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.45  # no value depends on it

POSITIONS = {  # d3, d7, d8, d14
    1: (2.455, 44.393, 3.785, 14.983409),
    2: (23.574, 19.135, 1.288, 17.480928),
    3: (44.047, 0.859, 2.669, 16.098945),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -7.3805e-05, -2.5972e-07, -2.8896e-09),
    12: (0.0, 6.9054e-05, -1.864e-05, -6.6155e-07),
    14: (0.0, 0.00013577, 3.4653e-06, 1.0039e-07),
}  # fmt: skip


def rows(d3, d7, d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (40.9574, 2.0, 1.80518),  # 1
        (25.3159, 10.5, 1.56965),
        (-299.5508, d3, None),
        (-58.2636, 1.0, 1.883),
        (11.901, 2.4997, None),  # 5
        (21.5836, 2.9996, 1.84666),
        (160.2411, d7, None),
        (0.0, d8, None),
        (8.3005, 7.0603, 1.7495),
        (-29.8276, 0.9885, None),  # 10
        (-9.2429, 0.6, 1.84666),
        (6.4901, 2.1375, None),
        (11.3449, 4.5875, 1.60311),
        (-9.194, d14, None),  # 14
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
