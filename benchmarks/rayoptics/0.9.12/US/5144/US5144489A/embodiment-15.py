"""Zoom lens, 10 elements, 28.8 to 78.503 mm, f/4.1 to 11.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (11.9991, 2.825244),
    2: (5.6215, 19.43958),
    3: (1.5718, 48.209921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -4.35e-06, 1.138e-07, -6.877e-10, 1.053e-12),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (19.971, 2.3, 1.72342),  # 1
        (27.854, 2.7, None),
        (-22.23, 1.6, 1.84042),
        (51.474, 2.0, None),
        (25.157, 1.1, 1.80411),  # 5
        (11.054, 4.1, 1.51823),
        (-31.668, 0.2, None),
        (21.715, 4.0, 1.51823),
        (-10.792, 1.1, 1.79631),
        (-16.642, 2.69, None),  # 10
        (0.0, 1.2, 1.54814),
        (-71.806, d12, None),
        (-20.681, 3.3, 1.78797),
        (-12.645, 2.5, None),
        (-10.815, 1.2, 1.86994),  # 15
        (-25.89, 2.9, None),
        (-15.0, 1.3, 1.49782),
        (-114.79, d18, None),  # 18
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
