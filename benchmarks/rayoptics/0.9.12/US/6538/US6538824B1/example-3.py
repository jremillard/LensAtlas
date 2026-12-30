"""Zoom lens, 7 elements, 4.50832 to 12.89769 mm, f/2.5349 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (12.95262, 1.68696, 1.18583, 1.2),
    2: (5.65324, 5.94052, 1.19589, 1.2),
    3: (2.0, 13.18015, 0.57807, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00041467, -4.7647e-06, -2.6213e-08),
    8: (0.0, -0.0005295, 1.0863e-07, -3.1802e-06),
    12: (0.0, 0.0015348, 8.2051e-05, -7.2915e-09),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-14880.0, 0.8, 1.6935),  # 1
        (9.3799, 0.3, None),
        (10.2288, 0.8, 1.757),
        (5.3486, 1.7182, None),
        (7.2124, 2.0519, 1.84666),  # 5
        (12.3788, d6, None),
        (0.0, 1.0, None),
        (4.3412, 3.0928, 1.8061),
        (-175.9817, 0.5, 1.84666),
        (3.5171, 0.7411, None),  # 10
        (5.4392, 1.5159, 1.6935),
        (27.142, d12, None),
        (47.2987, 1.7503, 1.8061),
        (-14.9152, d14, None),
        (0.0, 0.8, 1.51633),  # 15
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, d19, None),  # 19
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
