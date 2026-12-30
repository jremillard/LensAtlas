"""Zoom lens, 6 elements, 36.1 to 70.39 mm, f/3.89 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12
    1: (24.0, 47.929971),
    2: (9.99, 62.752699),
    3: (3.52, 76.100606),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.133867, -2.02846e-05, 2.11427e-08, -1.51817e-10, -1.98018e-12),
    5: (0.0, 4.13664e-06, -1.2488e-08, 1.88973e-11, 1.22899e-12),
    12: (0.0, 5.35064e-05, -2.09562e-07, 1.25943e-08, -1.25794e-10),
}  # fmt: skip


def rows(d5, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (4280.532, 1.3, 1.97),  # 1
        (21.673, 0.1, 1.62524),
        (18.51, 5.03, None),
        (29.704, 2.6, 1.9211),
        (92.96, d5, None),  # 5
        (0.0, 0.5, None),
        (17.964, 3.8, 1.6968),
        (-55.175, 3.0, None),
        (-30.992, 5.0, 1.84666),
        (89.999, 5.14, None),  # 10
        (110.771, 2.8, 1.58144),
        (-131.839, d12, None),  # 12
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
