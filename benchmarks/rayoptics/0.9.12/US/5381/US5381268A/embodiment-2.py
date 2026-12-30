"""Zoom lens, 7 elements, 24.7 to 48.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d14
    1: (26.084, 0.0, 35.8394),
    2: (11.0961, 4.5, 39.4375),
    3: (1.0914, 8.0, 46.5517),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    2: (-0.2, 0.0064786, 6.2265e-06, -4.5025e-09, 4.0713e-11, -8.7527e-14),
}  # fmt: skip


def rows(d4, d13, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (106.309, 1.8, 1.64),  # 1
        (17.85, 10.59, None),
        (24.351, 3.0, 1.80458),
        (33.427, d4, None),
        (28.919, 3.0, 1.744),  # 5
        (-466.108, 3.0, None),
        (21.988, 4.0, 1.72),
        (-90.342, 0.4, None),
        (-41.802, 4.5, 1.86074),
        (19.621, 1.1, None),  # 10
        (128.003, 1.2, 1.84042),
        (17.045, 4.5, 1.59507),
        (-19.767, d13, None),
        (0.0, d14, None),  # 14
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
