"""Zoom lens, 7 elements, 39.33 to 115.8 mm, f/3.8 to 11.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (14.16, 6.995858),
    2: (6.96, 29.851895),
    3: (2.69, 69.816769),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (6.5028, -0.00011286, -9.3251e-07, 3.6782e-09, -7.382e-11, 0.0),
    9: (11.0944, 3.4281e-05, 3.3435e-07, -1.8047e-10, -1.8363e-11, 1.2456e-13),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (229.62, 1.3, 1.7283),  # 1
        (46.52, 1.0, None),
        (28.44, 2.3, 1.5254),
        (30.39, 7.04, None),
        (32.03, 1.02, 1.7859),  # 5
        (14.71, 4.72, 1.5225),
        (-14.71, 1.2, None),
        (0.0, d8, None),
        (-78.84, 2.52, 1.5254),
        (-40.65, 2.98, None),  # 10
        (-23.75, 1.38, 1.4875),
        (-38.04, 4.65, None),
        (-12.61, 1.71, 1.6968),
        (-50.89, d14, None),  # 14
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
