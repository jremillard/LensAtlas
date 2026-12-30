"""Zoom lens, 5 elements, 5.952 to 17.097 mm, f/3.26 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (10.8, 8.64),
    2: (4.8, 12.53),
    3: (1.26, 19.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.766, 0.000315109, -1.4525e-07, 6.20761e-09, -1.86943e-09),
    6: (-3.522, 0.00333417, -0.000126709, 9.03084e-06, -3.57915e-07),
    9: (-36.821, 0.00085637, 0.000219507, -7.65093e-06, 2.14774e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (46.387, 1.0, 1.8061),  # 1
        (3.854, 1.77, None),
        (7.382, 1.62, 1.84666),
        (17.384, d4, None),
        (0.0, -0.26, None),  # 5
        (4.855, 2.52, 1.58313),
        (37.142, 2.32, 1.84666),
        (6.503, 1.93, 1.51633),
        (-15.584, d9, None),
        (0.0, 0.5, 1.54771),  # 10
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.53, None),  # 13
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
