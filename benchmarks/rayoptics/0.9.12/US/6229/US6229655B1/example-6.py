"""Zoom lens, 7 elements, 5.4 to 10.5 mm, f/2.74 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (10.406, 1.0, 2.837828),
    2: (5.264, 3.519, 2.836189),
    3: (1.5, 7.154, 2.808054),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00038905, 2.4379e-06, 3.8282e-07),
    12: (0.0, -0.0013386, -1.1975e-05, -5.3773e-06),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (13.38, 0.65, 1.7545),  # 1
        (5.89, 1.499, None),
        (12.328, 1.4, 1.5251),
        (5.632, 1.632, None),
        (7.068, 1.753, 1.84777),  # 5
        (10.246, d6, None),
        (0.0, 1.5, None),
        (5.643, 1.901, 1.79073),
        (-74.805, 0.921, None),
        (-12.842, 0.6, 1.72145),  # 10
        (5.928, 0.4, None),
        (11.144, 2.17, 1.5251),
        (-9.099, d13, None),
        (11.107, 3.164, 1.5168),
        (56.703, 0.796, None),  # 15
        (0.0, 3.4, 1.54426),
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
