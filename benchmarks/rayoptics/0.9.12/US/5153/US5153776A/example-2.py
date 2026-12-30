"""Zoom lens, 11 elements, 28.81 to 102.93 mm, f/2.88 to 8.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d23
    1: (28.5, 12.77, 6.5),
    2: (19.45, 4.95, 32.15),
    3: (1.5, 2.7, 64.84),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 1.972e-05, 1.227e-08, 1.3245e-09),
}  # fmt: skip


def rows(d6, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (55.502, 1.8, 1.7725),  # 1
        (35.208, 12.66, None),
        (-58.027, 1.4, 1.72916),
        (-1402.14, 0.43, None),
        (144.15, 3.31, 1.78472),  # 5
        (-342.728, d6, None),
        (32.964, 2.23, 1.49831),
        (96.707, 0.09, None),
        (20.343, 3.33, 1.50137),
        (130.602, 3.25, None),  # 10
        (-25.793, 1.2, 1.80518),
        (372.173, 1.0, None),
        (410.989, 4.0, 1.50137),
        (-24.801, 0.2, None),
        (78.978, 3.8, 1.53172),  # 15
        (-36.188, 0.5, None),
        (0.0, d17, None),
        (-26.112, 3.02, 1.69895),
        (-16.544, 2.3, None),
        (-18.568, 1.5, 1.7725),  # 20
        (-32.31, 3.63, None),
        (-14.514, 1.7, 1.7725),
        (-48.465, d23, None),  # 23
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
