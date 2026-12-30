"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (22.944, 44.915891),
    2: (12.029, 55.761652),
    3: (4.6, 69.703574),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.02323, -3.1833e-05, 1.1552e-07, -3.8664e-09, 2.3753e-11, 0.0),
    5: (0.1687, -2.605e-05, -7.3075e-09, -2.1403e-09, 1.1257e-11, 0.0),
    7: (0.0098, 9.5703e-05, 1.1262e-07, -8.2765e-09, -3.1146e-11, -2.1e-14),
    8: (-0.05257, 0.0001553, 5.1579e-07, 1.0239e-08, -5.5151e-10, 5e-12),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (64.581, 0.955, 1.744),  # 1
        (13.551, 4.9, None),
        (28.369, 3.11, 1.5834),
        (138.287, d4, None),
        (13.535, 5.9, 1.5168),  # 5
        (-164.533, 4.4, None),
        (-51.978, 3.459, 1.84666),
        (202.885, 2.0, None),
        (43.901, 2.0, 1.5168),
        (73.585, d10, None),  # 10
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
