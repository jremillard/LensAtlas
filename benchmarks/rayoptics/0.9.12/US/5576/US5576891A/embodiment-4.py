"""Zoom lens, 7 elements, 39.012 to 101.586 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (16.44, 7.450425),
    2: (7.84, 31.900875),
    3: (2.5, 71.434719),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.17104, 6.18063e-06, 1.2153e-07, 3.50072e-09, 3.87097e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (18.21, 2.12, 1.56732),  # 1
        (46.668, 1.74, None),
        (-16.094, 1.5, 1.835),
        (16.215, 0.12, None),
        (16.72, 4.45, 1.58913),  # 5
        (-18.435, 0.1, None),
        (81.333, 4.47, 1.58313),
        (-17.868, 0.5, None),
        (0.0, d9, None),
        (-55.016, 2.84, 1.70154),  # 10
        (-20.78, 2.6, None),
        (-19.08, 1.5, 1.7433),
        (-990.983, 3.65, None),
        (-16.991, 1.5, 1.5168),
        (-42.013, d15, None),  # 15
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
