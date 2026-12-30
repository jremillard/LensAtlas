"""Zoom lens, 7 elements, 39.2 to 101.5 mm, f/3.91 to 10.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14
    1: (11.18, 12.781356),
    2: (8.32, 21.265954),
    3: (2.13, 68.750919),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 9.41e-05, 6.894e-07, 6.443e-09, 0.0),
    12: (-0.04134, 8.892e-05, 1.36e-06, -1.373e-08, 2.038e-10),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (22.16, 1.8, 1.51741),  # 1
        (32.05, 1.02, None),
        (-23.99, 1.5, 1.80516),
        (-47.5, 3.28, None),
        (-81.27, 2.0, 1.48749),  # 5
        (-23.77, 0.28, None),
        (-62.51, 3.0, 1.48749),
        (-12.42, 0.5, None),
        (0.0, d9, None),
        (-41.4, 3.61, 1.62004),  # 10
        (-15.32, 3.04, None),
        (-9.8, 0.05, 1.52421),
        (-11.6, 1.3, 1.804),
        (-246.24, d14, None),  # 14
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
