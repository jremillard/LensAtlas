"""Zoom lens, 9 elements, 36 to 101.997 mm, f/2.76 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16
    1: (26.971, 7.090765),
    2: (10.552, 16.86248),
    3: (0.8, 33.30731),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.678334, -3.65059e-06, -9.23759e-08, 6.93335e-10, -7.90981e-12),
    15: (-0.722949, -1.31179e-05, 9.793e-09, -2.77086e-10, 1.46517e-12),
}  # fmt: skip


def rows(d4, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-78.808, 0.8, 1.883),  # 1
        (35.376, 1.25, None),
        (37.789, 3.752, 1.84666),
        (242.292, d4, None),
        (19.171, 9.588, 1.56138),  # 5
        (-29.928, 0.8, 1.762),
        (-67.594, 1.769, None),
        (0.0, 1.0, None),
        (20.66, 5.356, 1.56965),
        (-20.354, 2.142, 1.84666),  # 10
        (28.493, 12.776, None),
        (55.303, 9.134, 1.7552),
        (-12.964, 1.0, 1.8042),
        (-106.695, 5.462, None),
        (-14.359, 1.2, 1.8155),  # 15
        (-44.968, d16, None),  # 16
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
