"""Zoom lens, 8 elements, 4.39 to 13.28 mm, f/2.74 to 3.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (18.29793, 3.72779, 6.49849),
    2: (7.99696, 2.79199, 10.56281),
    3: (1.4, 3.65481, 18.38607),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 0.00086004, -1.3646e-05, 1.6576e-06),
    8: (0.0, -2.893e-05, 6.0475e-06, -1.4072e-07),
    14: (0.0, 0.0016825, 1.08e-05, 3.9927e-06),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (50.088, 2.3, 1.84666),  # 1
        (-35.1849, 0.2, None),
        (-65.7634, 1.0, 1.72916),
        (4.461, 3.1218, None),
        (13.0318, 1.1, 1.49241),  # 5
        (19.9534, d6, None),
        (0.0, 1.0, None),
        (14.3782, 1.0, 1.49241),
        (19.8421, 0.1, None),
        (5.44, 2.5, 1.51633),  # 10
        (-52.8689, 1.0, 1.7847),
        (14.9521, 0.8, None),
        (-987.0956, 1.2, 1.49241),
        (982.9308, d14, None),
        (15.7957, 1.8, 1.48749),  # 15
        (-17.0241, d16, None),
        (0.0, 1.9, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.15, None),  # 20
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
