"""Zoom lens, 6 elements, 28.84 to 77.6 mm, f/4.7 to 12.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d12
    1: (2.43, 10.17, 6.597584),
    2: (3.5, 4.28, 27.933834),
    3: (2.61, 2.0, 50.250947),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.8444e-05, -7.1995e-07, 5.249e-09, -1.2243e-11),
    3: (0.0, -0.00018594, -3.7422e-06, 2.698e-07, -4.0279e-09),
    4: (0.0, 9.4129e-05, 1.0181e-06, 2.0548e-07, -7.8191e-10),
    9: (0.0, 0.00011551, 2.5649e-06, -5.638e-08, 5.3148e-10),
    10: (0.0, -7.7298e-06, 2.6164e-06, -5.9295e-08, 3.9279e-10),
}  # fmt: skip


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-31.5, 2.0, 1.58423),  # 1
        (-25.285, d2, None),
        (-18.448, 2.0, 1.58423),
        (-24.63, 0.97, None),
        (170.848, 1.0, 1.834),  # 5
        (19.556, 5.0, 1.51633),
        (-8.957, 1.0, None),
        (0.0, d8, None),
        (-41.714, 2.53, 1.58423),
        (-28.435, 4.42, None),  # 10
        (-9.0, 1.4, 1.741),
        (-38.64, d12, None),  # 12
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
