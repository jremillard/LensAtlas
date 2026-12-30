"""Zoom lens, 9 elements, 36.501 to 102.002 mm, f/2.85 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (28.71, 7.128553),
    2: (11.254, 17.48186),
    3: (0.8, 34.80874),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.487009, -6.41598e-06, -3.71772e-08, -1.48947e-11, -1.77315e-12),
    15: (-0.473297, -9.27525e-06, -2.92442e-08, -1.30713e-10, 8.89361e-14),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-103.619, 0.8, 1.883),  # 1
        (33.579, 2.357, None),
        (38.362, 3.228, 1.84666),
        (174.058, d4, None),
        (19.672, 4.696, 1.51728),  # 5
        (-125.873, 1.601, None),
        (0.0, 0.8, None),
        (21.454, 3.536, 1.52642),
        (-575.287, 0.628, None),
        (-70.835, 1.618, 1.878),  # 10
        (15.667, 3.686, 1.48749),
        (-77.586, 13.073, None),
        (153.113, 2.212, 1.60342),
        (-83.41, 11.591, None),
        (-13.505, 0.8, 1.6779),  # 15
        (208.947, 3.663, 1.84666),
        (-66.42, d17, None),  # 17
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
