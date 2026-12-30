"""Zoom lens, 10 elements, 8.71 to 48.3 mm, f/2.89 to 3.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d20
    1: (1.018, 19.0, 8.382, 17.047, 0.0002379957),
    2: (11.283, 8.735, 4.61, 20.819, -0.0001936518),
    3: (18.104, 1.913, 5.179, 20.25, 0.0005614138),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.3467969725, -3.506050826e-05, -4.251705791e-07, 2.094701593e-08, -4.742574727e-10),
    18: (-0.2486252932, 4.953224677e-05, -7.859310777e-07, 6.897117528e-09, -4.599956246e-10),
}  # fmt: skip


def rows(d5, d10, d13, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (63.7836, 1.5, 1.84666),  # 1
        (30.4741, 6.26378, 1.713),
        (-334.4146, 0.1, None),
        (24.5563, 4.48721, 1.56384),
        (73.185, d5, None),  # 5
        (0.0, 1.0, 1.883),
        (8.6943, 4.28294, None),
        (-20.1897, 1.01, 1.48749),
        (10.7502, 2.80068, 1.84666),
        (41.0292, d10, None),  # 10
        (0.0, 1.5, None),
        (17.3999, 2.13607, 1.5176),
        (-135.4775, d13, None),
        (13.7563, 1.8, 1.84666),
        (7.6818, 3.32979, 1.48749),  # 15
        (-24.1785, 1.24776, None),
        (-8.2249, 1.87795, 1.5176),
        (-7.7694, d18, None),
        (0.0, 1.2, 1.5168),
        (0.0, d20, None),  # 20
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
out["total"] = None  # this program cannot calculate it
print(json.dumps(out))
