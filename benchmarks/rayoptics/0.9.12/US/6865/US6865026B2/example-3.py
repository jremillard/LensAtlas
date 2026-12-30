"""Zoom lens, 5 elements, 6.071 to 12.065 mm, f/2.89 to 4.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d11, d13
    1: (8.42, 3.47, 2.86),
    2: (5.1, 8.29, 1.33),
    3: (1.46, 12.92, 0.37),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000984126, -1.87411e-05, 3.49505e-06, 0.0),
    6: (0.0, 0.000742301, -3.81867e-05, 6.23611e-06, 0.0),
    8: (0.0, -0.00103059, -3.70672e-05, 1.3303e-07, -3.18164e-07),
    9: (0.0, 0.00012268, 3.61206e-05, -1.91324e-05, 1.13751e-06),
}  # fmt: skip


def rows(d6, d11, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (47.403, 1.0, 1.497),  # 1
        (6.426, 2.59, None),
        (0.0, 12.5, 1.7859),
        (0.0, 0.1, None),
        (45.064, 1.2, 1.58423),  # 5
        (41.299, d6, None),
        (0.0, 0.5, None),
        (4.982, 2.86, 1.7433),
        (-19.763, 0.3, None),
        (10.671, 0.8, 1.78472),  # 10
        (3.312, d11, None),
        (0.0, 2.0, 1.51633),
        (-9.083, d13, None),
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),  # 15
        (0.0, 0.8, 1.51633),
        (0.0, 1.02, None),  # 17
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
