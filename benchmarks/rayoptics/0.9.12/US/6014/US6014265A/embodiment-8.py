"""Zoom lens, 6 elements, 39.1 to 145.5 mm, f/4.36 to 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (0.2, 3.297, 18.629, 7.0),
    2: (9.132, 13.431, 8.495, 27.419),
    3: (17.978, 20.926, 1.0, 64.287),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 3.49942e-05, 4.4998e-07, 3.33849e-10, -1.91736e-10),
    12: (-0.64236, 2.55484e-05, 7.33897e-07, -1.36011e-08, 5.71927e-11),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-28.39, 2.494, 1.84666),  # 1
        (-92.579, 0.125, None),
        (85.188, 3.571, 1.48749),
        (-33.911, d4, None),
        (26.716, 2.66, 1.84666),  # 5
        (52.926, 5.303, None),
        (0.0, d7, None),
        (-16.233, 1.5, 1.84666),
        (-28.266, 1.211, None),
        (61.727, 5.0, 1.52542),  # 10
        (-16.849, d11, None),
        (-14.163, 2.0, 1.52542),
        (81.186, d13, None),  # 13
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
