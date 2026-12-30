"""Zoom lens, 9 elements, 5 to 49.99 mm, f/2.8 to 3.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d12, d13, d15, d18, d22
    1: (1.0, 20.256, 3.0, 6.719, 6.095, 1.996402),
    2: (12.463, 8.793, 1.328, 5.911, 8.565, 1.98975),
    3: (20.256, 1.0, 1.0, 9.358, 5.446, 2.010094),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.0891e-10, 2.96073e-13, -8.85701e-16, 0.0),
    14: (0.0, -0.00012463, 8.3064e-06, -9.2548e-07, 3.7714e-08),
    18: (0.0, 0.00012648, -1.0561e-06, 8.2025e-09, -4.76e-10),
}  # fmt: skip


def rows(d6, d12, d13, d15, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (75.883, 1.4, 1.84666),  # 1
        (34.384, 5.7, 1.72916),
        (-298.508, 0.15, None),
        (24.844, 3.6, 1.72916),
        (60.31897, 0.0, 1001.0),  # 5
        (60.32093, d6, None),
        (57.959, 0.9, 1.83481),
        (8.6, 4.0, None),
        (-19.933, 0.9, 1.6516),
        (7.999, 0.6, None),  # 10
        (9.233, 2.5, 1.84666),
        (37.068, d12, None),
        (0.0, d13, None),
        (12.491, 2.5, 1.48749),
        (-620.74, d15, None),  # 15
        (12.6, 0.9, 1.84666),
        (6.623, 4.8, 1.6516),
        (-28.251, d18, None),
        (0.0, 2.0, 1.54771),
        (0.0, 1.0, None),  # 20
        (0.0, 1.0, 1.51633),
        (0.0, d22, None),  # 22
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
