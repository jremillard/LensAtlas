"""Zoom lens, 9 elements, 39.14 to 104.88 mm, f/4.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d18
    1: (3.06, 13.53, 6.000596),
    2: (10.06, 6.39, 23.237536),
    3: (15.42, 1.25, 50.390463),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.338, 1.03e-05, -3.79e-08, 1.22e-09, -2.83e-11),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (29.11, 1.3, 1.84666),  # 1
        (22.29, 0.5, None),
        (18.14, 2.3, 1.48749),
        (102.18, d4, None),
        (0.0, 2.1, None),  # 5
        (-15.71, 2.45, 1.48749),
        (165.2, 1.0, None),
        (155.07, 2.5, 1.80518),
        (-39.18, 2.5, None),
        (31.52, 1.4, 1.84666),  # 10
        (13.51, 4.8, 1.58313),
        (-24.33, d12, None),
        (-25.09, 2.5, 1.84666),
        (-17.97, 0.2, None),
        (-25.89, 1.4, 1.713),  # 15
        (-188.79, 4.26, None),
        (-19.44, 1.7, 1.72),
        (-88.56, d18, None),  # 18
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
