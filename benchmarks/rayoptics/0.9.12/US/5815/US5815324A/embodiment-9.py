"""Zoom lens, embodiment 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7
    1: (6.361, 13.52619),
    2: (3.903, 25.34534),
    3: (2.0, 40.19494),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.00050176, 6.6872e-06, -1.1529e-06, 2.3216e-08, -2.0129e-09, 1.7255e-10, 0.0),
    2: (0.0, 3.9318e-07, -2.0835e-06, 3.116e-07, -1.5213e-08, -5.1514e-10, 4.6299e-11, 0.0),
    4: (0.0, 0.00017577, 1.5346e-07, 2.0743e-07, -1.4592e-09, -1.4056e-10, 2.2878e-12, 6.0774e-14),
    5: (0.0, -9.7056e-05, 3.9243e-06, -1.9724e-07, 1.9476e-09, 4.9383e-11, -1.0674e-12, 0.0),
}  # fmt: skip


def rows(d3, d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (-48.073, 7.116, 1.51178),  # 1
        (-8.333, 1.0, None),
        (0.0, d3, None),
        (-16.84, 5.0, 1.62017),
        (-18.754, 3.4, None),  # 5
        (-6.789, 3.349, 1.6398),
        (-14.252, d7, None),  # 7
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
