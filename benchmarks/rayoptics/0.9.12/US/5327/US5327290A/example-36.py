"""Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (12.461, 10.447536),
    2: (7.385, 27.315059),
    3: (4.0, 52.077633),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.1243, -0.00013352, -2.2319e-07, -1.8564e-08, 2.7791e-10, -2.9732e-12),
    2: (0.5798, -9.7176e-05, -1.8961e-07, 2.099e-09, -5.8572e-11, -5.0061e-13),
    5: (-0.05459, 7.0385e-05, 1.7433e-07, 1.3345e-08, -2.7731e-10, 1.8257e-12),
    6: (-0.00434, 8.7637e-06, 2.7499e-07, -3.2285e-09, 2.3672e-13, -1.3116e-14),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (22.992, 2.943, 1.84666),  # 1
        (15.542, 4.284, None),
        (53.885, 5.221, 1.5168),
        (-12.305, d4, None),
        (-34.385, 2.4, 1.5834),  # 5
        (-28.763, 5.8, None),
        (-10.364, 1.044, 1.7425),
        (-31.13, d8, None),  # 8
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
