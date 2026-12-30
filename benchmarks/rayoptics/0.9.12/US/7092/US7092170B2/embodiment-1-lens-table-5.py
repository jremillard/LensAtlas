"""Zoom lens, 6 elements, 8.068 to 23.274 mm, f/2.9 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (18.78, 7.45, 3.29),
    2: (8.34, 14.41, 2.34),
    3: (1.54, 23.06, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.224, 0.000115285, 8.39751e-07, -2.79967e-08, 3.18923e-10),
    6: (-0.726, -0.000347679, -2.49225e-05, 6.50686e-07, -7.77039e-08),
    7: (1.958, -0.000135093, -2.32879e-05, 2.62867e-07, -4.12333e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.5, 1.77377),  # 1
        (8.155, 3.36, None),
        (15.204, 1.65, 1.84666),
        (38.711, d4, None),
        (0.0, 0.8, None),  # 5
        (8.232, 2.99, 1.51633),
        (-15.571, 0.1, None),
        (9.472, 2.09, 1.6968),
        (-50.0, 1.0, 1.68893),
        (4.569, d10, None),  # 10
        (40.201, 2.5, 1.76802),
        (-33.383, d12, None),
        (0.0, 0.95, 1.54771),
        (0.0, 0.55, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.9, None),  # 16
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
