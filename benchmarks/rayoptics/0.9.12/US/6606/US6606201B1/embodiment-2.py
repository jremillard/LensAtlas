"""Zoom lens for a projector, 10 elements, 21 to 17.5 mm, f/2.25 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.87  # no value depends on it

POSITIONS = {  # d4, d8, d12, d22
    1: (6.939, 2.669, 11.07, 7.000686),
    2: (9.267, 5.005, 6.405, 7.00076),
    3: (11.411, 6.464, 2.803, 7.000468),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.060506, 5.3927e-06, -5.3237e-08, 4.6953e-11, -4.4854e-13),
}  # fmt: skip


def rows(d4, d8, d12, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (42.996, 2.5, 1.618),  # 1
        (18.0, 7.639, None),
        (31.04, 2.5, 1.5251),
        (16.454, d4, None),
        (-182.344, 3.65, 1.75),  # 5
        (-48.931, 8.174, None),
        (29.57, 2.954, 1.75),
        (62.412, d8, None),
        (0.0, 4.5, None),
        (335.161, 2.5, 1.75),  # 10
        (29.305, 5.045, 1.6935),
        (-50.749, d12, None),
        (-31.93, 2.5, 1.75),
        (50.847, 3.344, None),
        (-162.133, 5.384, 1.618),  # 15
        (-30.112, 0.3, None),
        (608.239, 4.998, 1.618),
        (-56.155, 0.3, None),
        (44.903, 6.034, 1.7545),
        (-184.68, 2.0, None),  # 20
        (0.0, 28.0, 1.5168),
        (0.0, d22, None),  # 22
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
