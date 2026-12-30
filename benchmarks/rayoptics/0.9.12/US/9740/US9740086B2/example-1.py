"""Projection zoom lens, 18 elements, 37.24 to 44.68 mm, f/2.39 to 2.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d17, d21, d29, d35
    1: (12.92, 107.89, 23.34, 13.67, 0.8, 20.7),
    2: (12.92, 71.33, 35.37, 16.07, 3.13, 40.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-1.002, 3.16208e-07, -2.27133e-11, -3.23103e-15, -2.20822e-19, 7.7216e-23, -3.53694e-26, 2.46508e-30),
    4: (-0.335, 1.19091e-07, -7.8622e-11, 3.06546e-14, -2.93411e-17, 8.70986e-21, -1.37616e-24, 9.35687e-29),
}  # fmt: skip


def rows(d4, d14, d17, d21, d29, d35):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (335.376, 9.076, 1.51633),  # 1
        (702.836, 0.3, None),
        (105.439, 5.0, 1.53116),
        (71.594, d4, None),
        (96.772, 4.0, 1.84666),  # 5
        (50.131, 26.53, None),
        (-1007.624, 3.5, 1.618),
        (86.2, 19.498, None),
        (-92.024, 3.2, 1.437),
        (242.95, 9.337, None),  # 10
        (-335.752, 4.46, 1.84666),
        (-205.384, 1.0, None),
        (156.742, 19.443, 1.60342),
        (-153.835, d14, None),
        (0.0, 35.276, None),  # 15
        (120.32, 8.207, 1.69895),
        (373.545, d17, None),
        (105.477, 6.767, 1.48749),
        (-1968.326, 9.253, None),
        (93.78, 2.0, 1.497),  # 20
        (57.203, d21, None),
        (-60.94, 2.6, 1.90366),
        (490.086, 0.579, None),
        (190.114, 12.575, 1.8061),
        (-79.729, 0.3, None),  # 25
        (1107.211, 12.851, 1.497),
        (-56.674, 2.473, None),
        (-51.456, 2.0, 1.8061),
        (-87.986, d29, None),
        (176.144, 14.894, 1.437),  # 30
        (-68.984, 0.2, None),
        (-80.185, 2.8, 1.8061),
        (94.507, 1.866, None),
        (104.788, 13.954, 1.437),
        (-123.359, d35, None),  # 35
        (265.676, 9.283, 1.80809),
        (-244.816, 10.0, None),
        (0.0, 85.0, 1.5168),
        (0.0, 22.48, None),  # 39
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
print(json.dumps(out))
