"""Zoom lens, 7 elements, 28.142 to 52.618 mm, f/4 to 7.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (12.5211, 6.807137),
    2: (6.9297, 19.789793),
    3: (3.3648, 35.266215),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.23, 3.604e-05, -1.794e-07, 3.413e-09, -3.461e-11),
    11: (0.63, 3.473e-05, 2.788e-07, -2.603e-09, 4.453e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-65.8049, 1.507, 1.7424),  # 1
        (50.0399, 4.772, None),
        (21.5032, 2.6372, 1.62588),
        (-31.7347, 0.7535, None),
        (-14.5895, 3.2023, 1.72342),  # 5
        (12.3597, 2.7628, 1.56883),
        (-20.3652, 0.1256, None),
        (35.6224, 2.386, 1.48749),
        (-16.7245, 1.4711, None),
        (0.0, d10, None),  # 10
        (-30.6156, 3.3907, 1.7424),
        (-20.5974, 4.6465, None),
        (-10.4052, 1.2558, 1.6516),
        (-76.0143, d14, None),  # 14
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
