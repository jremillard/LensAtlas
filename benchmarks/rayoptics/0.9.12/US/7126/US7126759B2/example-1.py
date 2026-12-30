"""Zoom lens, 14 elements, 16.5 to 49.5 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.82  # no value depends on it

POSITIONS = {  # d5, d12, d18, d25
    1: (43.7736, 1.35, 18.1942, 38.59974),
    2: (14.3103, 14.0472, 11.4543, 43.10565),
    3: (2.376, 25.9879, 3.4629, 52.30928),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 4.0525e-06, 6.1104e-10, 8.188e-12, -1.4656e-14, 1.147e-17),
    6: (0.0, -2.0928e-06, 1.2437e-09, 1.6582e-12, 0.0, 0.0),
    11: (0.0, 1.8287e-06, -7.9932e-10, 5.2004e-13, -1.7145e-15, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (76.2729, 2.5, 1.744429),  # 1
        (23.2876, 22.7082, None),
        (-64.3264, 1.3, 1.5924),
        (94.5578, 2.9406, 1.80518),
        (2047.8525, d5, None),  # 5
        (212.8974, 3.1597, 1.6779),
        (-110.2891, 0.1, None),
        (122.316, 1.0, 1.84666),
        (34.9545, 5.0514, 1.618),
        (-171.312, 4.698, None),  # 10
        (50.7936, 5.3, 1.739929),
        (-290.3704, d12, None),
        (0.0, 1.2, None),
        (185.3843, 3.7, 1.84666),
        (-28.5773, 1.0, 1.804),  # 15
        (110.086, 1.9, None),
        (-41.1906, 1.0, 1.804),
        (84.5433, d18, None),
        (-115.2418, 5.0, 1.56907),
        (-34.7029, 0.1, None),  # 20
        (-1329.5201, 4.0, 1.618),
        (-42.2832, 0.1, None),
        (48.4541, 5.3788, 1.49782),
        (-32.1426, 1.0, 1.84666),
        (-732.5906, d25, None),  # 25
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
