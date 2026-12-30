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
    1: (50.617, 45.737453),
    2: (20.684, 54.157347),
    3: (0.8, 64.699957),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -8.4842e-06, -5.6384e-09, -5.675e-12, -8.7779e-16),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (84.0072, 1.877, 1.6968),  # 1
        (30.1373, 8.5, None),
        (-156.6003, 1.388, 1.6516),
        (57.6863, 4.145, None),
        (52.9905, 5.098, 1.79952),  # 5
        (-2340.4491, d6, None),
        (63.0732, 1.962, 1.49216),
        (117.8839, 0.043, None),
        (32.6381, 4.964, 1.617),
        (-95.5132, 3.172, None),  # 10
        (58.4663, 4.511, 1.72),
        (-43.8854, 1.31, 1.7495),
        (60.9263, 3.002, None),
        (102.9736, 0.972, 1.74077),
        (22.6684, 4.364, None),  # 15
        (-75.2193, 3.655, 1.6668),
        (-30.2374, d17, None),  # 17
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
