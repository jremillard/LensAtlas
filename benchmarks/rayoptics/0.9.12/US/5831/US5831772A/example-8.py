"""Zoom lens, 9 elements, 39.3 to 104.29 mm, f/3.9 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d17
    1: (3.0, 11.92, 7.103958),
    2: (8.21, 5.53, 25.46806),
    3: (16.9, 1.14, 47.8105),
}

ASPHERES = {  # surface: K, A4, A6
    9: (0.0, -1.364e-05, 4.224e-08),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (32.55, 1.5, 1.84666),  # 1
        (23.75, 0.5, None),
        (20.34, 2.5, 1.48749),
        (201.6, d4, None),
        (0.0, 2.0, None),  # 5
        (-16.41, 1.2, 1.51633),
        (62.12, 6.4, 1.6398),
        (-25.54, 4.0, None),
        (90.74, 6.0, 1.58313),
        (-10.7, 1.1, 1.84666),  # 10
        (-17.62, d11, None),
        (-34.36, 2.3, 1.84666),
        (-21.02, 0.12, None),
        (-34.8, 1.4, 1.713),
        (217.69, 5.0, None),  # 15
        (-17.02, 1.7, 1.713),
        (-90.19, d17, None),  # 17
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
