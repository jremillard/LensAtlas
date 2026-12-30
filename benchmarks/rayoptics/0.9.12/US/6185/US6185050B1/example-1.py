"""Zoom lens, 7 elements, 21.86 to 56.02 mm, f/5 to 10.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (8.8, 3.726402),
    2: (4.83, 15.018291),
    3: (2.4, 32.739038),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (14.1682, -0.000215469, -3.38084e-06, -5.67767e-08, -1.90293e-11, 0.0),
    4: (12.277, 0.000149718, 1.58088e-06, -6.22027e-08, 2.57354e-09, 0.0),
    10: (-75.7405, 0.000149179, -8.45179e-07, 1.42341e-07, -4.16982e-09, 6.14528e-11),
    11: (-500.383, 0.000291217, -1.35441e-05, 5.91198e-07, -1.40109e-08, 1.47158e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.8, 1.84666),  # 1
        (60.623, 0.5, None),
        (34.376, 1.2, 1.583),
        (35.015, 3.4, None),
        (-41.798, 0.6, 1.834),  # 5
        (17.319, 2.1, 1.58144),
        (-17.407, 0.2, None),
        (39.615, 2.6, 1.51633),
        (-9.959, d9, None),
        (97.625, 1.7, 1.583),  # 10
        (58.748, 5.65, None),
        (-7.817, 0.8, 1.7725),
        (-25.201, d13, None),  # 13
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
