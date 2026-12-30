"""Zoom lens, 5 elements, 7.2 to 20.9 mm, f/3.69 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (21.234, 3.0, 9.194166),
    2: (10.062, 8.55, 9.195068),
    3: (3.5, 17.998, 9.184446),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00016239, -1.8686e-06, 6.5406e-08, -3.9915e-10, -3.3141e-12),
    6: (0.0, -0.00018532, 6.7274e-06, 1.259e-08, -3.4303e-10, -6.631e-14),
    7: (0.0, 0.00021513, 7.6806e-06, 7.638e-08, 1.7846e-10, 3.0791e-13),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (45.842, 1.619, 1.76743),  # 1
        (5.996, 2.906, None),
        (8.207, 2.277, 1.80518),
        (11.029, d4, None),
        (0.0, 1.5, None),  # 5
        (9.493, 3.265, 1.51178),
        (-16.257, 2.138, None),
        (59.479, 2.122, 1.84666),
        (11.539, 1.246, None),
        (-474.575, 2.345, 1.54072),  # 10
        (-11.957, d11, None),
        (0.0, 4.0, 1.5168),
        (0.0, d13, None),  # 13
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
