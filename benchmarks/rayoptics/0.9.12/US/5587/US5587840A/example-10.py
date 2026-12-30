"""Zoom lens, 7 elements, 29.09 to 109.41 mm, f/5.7 to 9.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d7, d13, d15
    1: (0.5, 3.24, 2.91, 11.96, 5.836381),
    2: (7.88, 6.03, 8.74, 6.13, 23.613655),
    3: (17.66, 10.06, 12.34, 2.53, 50.221588),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.65112, -5.47628e-05, 1.29847e-06, -9.17269e-09, 4.43356e-12),
    14: (-0.572769, 8.491e-05, 7.24403e-07, -7.58132e-09, 2.20266e-11),
}  # fmt: skip


def rows(d4, d6, d7, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (195.669, 3.31, 1.48749),  # 1
        (-39.863, 0.16, None),
        (-37.259, 1.2, 1.846659),
        (-111.494, d4, None),
        (16.244, 2.56, 1.728249),  # 5
        (23.259, d6, None),
        (0.0, d7, None),
        (-10.568, 1.0, 1.834),
        (-19.878, 0.15, None),
        (39.18, 3.51, 1.48749),  # 10
        (-16.607, 0.13, None),
        (-115.296, 3.76, 1.583126),
        (-15.25, d13, None),
        (-10.597, 2.01, 1.66532),
        (-607.286, d15, None),  # 15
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
