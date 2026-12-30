"""Zoom lens, 7 elements, 24.7 to 48.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d14
    1: (24.4705, 0.0, 38.3706),
    2: (10.4622, 5.0, 42.2165),
    3: (1.1112, 8.0, 50.8108),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    2: (-0.225, 0.0048718, 3.1467e-06, -1.0472e-08, 3.7717e-11, -2.5516e-13),
}  # fmt: skip


def rows(d4, d13, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (91.163, 1.8, 1.64),  # 1
        (16.351, 12.33, None),
        (23.425, 3.0, 1.80458),
        (29.572, d4, None),
        (26.691, 3.0, 1.66755),  # 5
        (-452.851, 3.0, None),
        (21.859, 4.0, 1.72),
        (-335.716, 0.5, None),
        (-47.06, 4.5, 1.86074),
        (18.585, 0.9, None),  # 10
        (68.945, 1.2, 1.84042),
        (21.066, 4.5, 1.59507),
        (-20.536, d13, None),
        (0.0, d14, None),  # 14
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
                coefs=[*terms],  # starts with r^2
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
