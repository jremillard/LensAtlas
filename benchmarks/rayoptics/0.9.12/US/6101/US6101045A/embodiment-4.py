"""Zoom lens, 5 elements, 36 to 68.6 mm, f/3.57 to 6.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (12.407, 7.106802),
    2: (7.159, 19.79564),
    3: (3.5, 36.65199),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-0.004, 0.0, -0.00024279759, 0.0, -3.9296531e-07, 0.0, 6.8863972e-10, 0.0, -2.5225397e-10, 0.0, 4.0201387e-12, 0.0, 0.0),
    2: (0.0, 0.0, -0.00021274712, 0.0, 1.5034135e-06, 0.0, -5.9831747e-08, 0.0, 1.2386784e-09, 0.0, -8.3577193e-12, 0.0, 0.0),
    8: (0.0, 5.4419114e-05, 4.8059016e-05, 3.0448522e-06, -3.0343573e-07, -3.6342435e-08, 2.6691497e-08, -1.9327248e-09, -1.7101988e-11, -1.2610123e-12, 4.7962514e-13, 0.0, 1.2987522e-15),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (41.0, 2.485, 1.84506),  # 1
        (23.818, 3.803, None),
        (4874.482, 3.854, 1.5168),
        (-12.949, 1.261, None),
        (0.0, 1.261, None),  # 5
        (37.895, 2.028, 1.5168),
        (90.0, d7, None),
        (-33.818, 3.397, 1.5251),
        (-22.227, 5.042, None),
        (-10.594, 1.261, 1.713),  # 10
        (-42.637, d11, None),  # 11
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
