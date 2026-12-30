"""Zoom lens, 9 elements, 35.9 to 67.7 mm, f/2.9 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17
    1: (47.161, 46.151059),
    2: (19.305, 54.828177),
    3: (0.8, 65.690626),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -8.5518e-06, -5.6789e-09, -4.4326e-12, -1.6044e-14),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (69.6747, 2.15, 1.72916),  # 1
        (30.0009, 9.003, None),
        (-216.674, 1.83, 1.6583),
        (50.7501, 4.429, None),
        (49.6999, 4.3, 1.8044),  # 5
        (480.7704, d6, None),
        (60.0885, 2.0, 1.49216),
        (79.4305, 0.1, None),
        (32.5256, 5.2, 1.617),
        (-92.2789, 3.326, None),  # 10
        (50.7888, 4.005, 1.7432),
        (-50.2872, 1.3, 1.7495),
        (81.1312, 3.008, None),
        (746.4308, 1.0, 1.7552),
        (23.3372, 4.5, None),  # 15
        (-89.8587, 3.3, 1.6668),
        (-29.6676, d17, None),  # 17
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
