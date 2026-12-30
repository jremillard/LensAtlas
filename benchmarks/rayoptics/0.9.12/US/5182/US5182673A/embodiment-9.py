"""Zoom lens, 8 elements, 36.504 to 102.032 mm, f/2.9 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (30.402, 7.83199),
    2: (11.879, 17.45254),
    3: (0.8, 33.53609),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.60175, -9.92714e-06, -8.10259e-08, 1.17072e-10, -2.49873e-12),
    16: (-0.709399, -2.29734e-05, -5.85055e-08, -1.52179e-09, 6.28546e-12),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-83.38, 0.8, 1.883),  # 1
        (33.027, 1.073, None),
        (34.906, 4.36, 1.78472),
        (647.228, d4, None),
        (19.178, 6.721, 1.5168),  # 5
        (-187.184, 1.664, None),
        (0.0, 0.8, None),
        (30.373, 3.563, 1.51742),
        (-31.353, 0.1, None),
        (-32.321, 0.8, 1.84666),  # 10
        (152.357, 6.0, None),
        (0.0, 11.287, None),
        (276.854, 7.042, 1.69895),
        (-11.945, 0.8, 1.883),
        (-86.726, 6.101, None),  # 15
        (-11.369, 0.8, 1.497),
        (-31.513, d17, None),  # 17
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
