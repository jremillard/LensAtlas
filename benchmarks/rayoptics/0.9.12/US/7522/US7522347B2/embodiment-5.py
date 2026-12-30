"""Zoom lens, 7 elements, 6.42 to 18.49 mm, f/1.87 to 3.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d11, d13, d17
    1: (14.46707, 2.2, 2.41629, 3.12835, 0.50012),
    2: (7.07125, 6.43367, 2.29056, 2.29609, 0.50001),
    3: (2.86615, 10.48474, 3.84331, 1.6, 0.4995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.9537, 0.0, 2.4737e-06, -3.9226e-08, 0.0),
    3: (-0.9087, 7.1688e-05, 3.7777e-06, -4.977e-08, 0.0),
    5: (-1.9337, -0.00034869, -2.2526e-05, -5.7283e-08, 0.0),
    6: (-5.9352, -0.00037375, -6.1314e-06, -1.7507e-07, 0.0),
    7: (0.2051, 8.5095e-05, 1.8765e-05, 4.8202e-07, 1.0705e-08),
    10: (43.0913, -0.0002692, -1.0679e-05, 1.0544e-06, 0.0),
    12: (0.0, -0.00041294, 3.6637e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-12.957, 0.8, 1.52542),  # 1
        (10.4409, 0.7032, 1.63494),
        (22.2162, d3, None),
        (0.0, 0.3, None),
        (8.6298, 1.8448, 1.83481),  # 5
        (-26.5988, 0.0791, None),
        (7.1432, 1.7812, 1.83481),
        (-239.3124, 0.4, 1.8081),
        (3.9396, d9, None),
        (-42.3355, 0.5, 1.52542),  # 10
        (19.6055, d11, None),
        (64.2346, 1.38, 1.83481),
        (-9.6, d13, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, d17, None),  # 17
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
