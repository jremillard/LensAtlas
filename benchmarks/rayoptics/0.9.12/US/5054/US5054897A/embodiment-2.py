"""Video lens, 8 elements, 8.5 to 19 mm, f/2 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.42  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (21.038, 7.716, 0.998083),
    2: (9.565, 11.149, 0.9973894),
    3: (1.891, 16.282, 0.9956067),
}

ASPHERES = {  # surface: K, A4, A6
    3: (-25.8014, 1.8241e-06, 5.449e-07),
    6: (-1331.74, 7.877e-07, 5.1245e-08),
    10: (-0.022586, -6.9179e-06, 2.0174e-07),
    13: (0.060281, 3.8547e-05, -1.799e-06),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (17.406, 1.1, 1.834),  # 1
        (8.306, 2.89, None),
        (-37.102, 1.5, 1.49154),
        (13.451, 1.11, None),
        (13.557, 2.5, 1.585),  # 5
        (671.382, d6, None),
        (0.0, 1.5, None),
        (31.829, 2.7, 1.5168),
        (-25.755, 0.2, None),
        (8.692, 5.1, 1.49154),  # 10
        (-38.601, 0.5, None),
        (-19.994, 2.46, 1.585),
        (7.04, 1.25, None),
        (15.485, 2.8, 1.5168),
        (-18.251, d15, None),  # 15
        (0.0, 5.0, 1.5168),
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
