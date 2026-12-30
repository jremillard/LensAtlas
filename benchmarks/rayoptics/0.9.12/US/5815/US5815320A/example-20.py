"""Zoom lens, 9 elements, 39.45 to 111.68 mm, f/3.97 to 8.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d11, d17
    1: (2.8, 3.49, 15.98, 6.086978),
    2: (13.31, 2.7, 7.2, 26.2071),
    3: (24.53, 1.24, 1.09, 54.15872),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.758857, 8.3999e-07, 7.94711e-08, -2.28707e-09, 1.23435e-11),
}  # fmt: skip


def rows(d4, d8, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (31.422, 1.4, 1.84666),  # 1
        (25.593, 0.7, None),
        (22.503, 2.4, 1.48749),
        (98.172, d4, None),
        (0.0, 2.68, None),  # 5
        (-12.34, 2.8, 1.51742),
        (-43.74, 3.35, 1.72825),
        (-17.421, d8, None),
        (31.996, 1.1, 1.84666),
        (14.811, 4.0, 1.58313),  # 10
        (-38.589, d11, None),
        (-28.321, 2.5, 1.84666),
        (-19.532, 0.15, None),
        (-29.987, 1.4, 1.713),
        (-121.199, 4.09, None),  # 15
        (-20.813, 1.7, 1.7432),
        (-134.922, d17, None),  # 17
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
