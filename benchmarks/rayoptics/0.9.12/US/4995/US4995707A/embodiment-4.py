"""Zoom lens, 8 elements, 9 to 54 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d7, d9, d16
    1: (2.997, 5.718, 34.536, 22.938084),
    2: (22.891, 13.148, 7.212, 22.937999),
    3: (34.871, 4.599, 3.781, 22.937137),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 0.00017013, -4.9325e-07, 5.1169e-10),
    11: (0.0, -6.6259e-06, -1.3915e-06, 3.5898e-08),
    16: (0.0, 0.00018039, 1.894e-06, 7.8182e-09),
}  # fmt: skip


def rows(d5, d7, d9, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (134.5978, 2.0, 1.80518),  # 1
        (54.6822, 8.4645, 1.60311),
        (-170.0069, 0.125, None),
        (38.796, 4.4327, 1.60311),
        (124.0763, d5, None),  # 5
        (-18.2073, 0.9988, 1.60311),
        (12.0955, d7, None),
        (-35.2295, 1.4523, 1.84666),
        (-23.5161, d9, None),
        (0.0, 2.9726, None),  # 10
        (22.2896, 4.3361, 1.7495),
        (63.5937, 12.0062, None),
        (-14.6718, 0.726, 1.84666),
        (-173.6711, 0.5703, None),
        (26.0755, 3.3425, 1.60311),  # 15
        (-9.8381, d16, None),  # 16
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
