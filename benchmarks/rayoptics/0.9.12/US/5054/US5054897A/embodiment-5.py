"""Video lens, 8 elements, 9 to 18 mm, f/2 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.45  # no value depends on it

POSITIONS = {  # d6, d17
    1: (19.658, 12.8933),
    2: (9.244, 15.87911),
    3: (1.88, 20.10389),
}

ASPHERES = {  # surface: K, A4, A6
    3: (-57.759, -5.9984e-05, 9.4566e-07),
    5: (0.49682, -7.1886e-06, 3.0882e-07),
    12: (-0.058431, 0.0, 0.0),
    14: (3.64553, -2.8212e-05, 1.851e-06),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (12.055, 1.0, 1.834),  # 1
        (7.364, 2.81, None),
        (-35.98, 1.6, 1.49154),
        (12.753, 1.15, None),
        (13.339, 2.5, 1.585),  # 5
        (118.155, d6, None),
        (0.0, 1.2, 1.49154),
        (0.0, 1.5, None),
        (0.0, 1.5, None),
        (39.215, 2.8, 1.5168),  # 10
        (-32.265, 0.2, None),
        (8.683, 5.0, 1.49154),
        (-23.368, 0.54, None),
        (-18.814, 2.59, 1.585),
        (7.269, 1.25, None),  # 15
        (15.053, 3.0, 1.51742),
        (-20.195, d17, None),  # 17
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
