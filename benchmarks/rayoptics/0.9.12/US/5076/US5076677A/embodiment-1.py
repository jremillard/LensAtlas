"""Zoom lens, 8 elements, 28.8 to 68.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d17
    1: (41.5241, -0.4403, 40.5564),
    2: (12.6069, 3.9997, 52.4443),
    3: (1.9974, 5.9997, 64.6927),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.008e-06, 5.53e-09, 1.571e-11, 5.697e-14),
}  # fmt: skip


def rows(d6, d16, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (170.505, 1.8, 1.77279),  # 1
        (22.464, 5.8, None),
        (66.081, 2.0, 1.50137),
        (28.454, 4.1, None),
        (34.055, 5.4, 1.68893),  # 5
        (175.461, d6, None),
        (0.0, 0.5, None),
        (38.533, 4.0, 1.48749),
        (-90.438, 0.1, None),
        (29.295, 3.1, 1.48749),  # 10
        (67.165, 0.1, None),
        (20.749, 5.5, 1.4645),
        (-79.477, 7.05, 1.80384),
        (16.202, 2.5, None),
        (392.241, 3.0, 1.57501),  # 15
        (-35.608, d16, None),
        (0.0, d17, None),  # 17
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
