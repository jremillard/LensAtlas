"""Zoom lens, 13 elements, 39.3 to 145 mm, f/4.5 to 11.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21, d27
    1: (2.09, 18.625, 8.292814),
    2: (14.802, 5.522, 50.885891),
    3: (18.166, 1.539, 87.885759),
    4: (18.577, 0.817, 98.708897),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.6572e-06, -1.0996e-08, 4.4878e-10, -3.4885e-12),
    21: (0.0, 9.7261e-06, 1.9926e-08, -3.6802e-10, 2.0193e-12),
    23: (0.0, -6.878e-07, 9.9067e-09, 6.9513e-11, -4.9493e-13),
}  # fmt: skip


def rows(d6, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (5475.5289, 1.72, 1.834),  # 1
        (50.6199, 1.2, None),
        (79.7805, 3.65, 1.64),
        (413.2292, 0.2, None),
        (33.499, 5.25, 1.497),  # 5
        (-110.0606, d6, None),
        (-32.002, 1.62, 1.841),
        (21.9789, 1.308, None),
        (27.9975, 2.72, 1.78472),
        (-41.0641, 2.0, None),  # 10
        (-23.2209, 1.85, 1.7),
        (-30.0726, 3.85, None),
        (0.0, 2.15, None),
        (-232.0353, 2.75, 1.618),
        (-36.8408, 0.35, None),  # 15
        (65.9953, 3.24, 1.60881),
        (-28.2241, 0.585, None),
        (-24.1104, 1.75, 1.7847),
        (52.7043, 0.855, None),
        (61.9805, 4.0, 1.6172),  # 20
        (-22.1366, d21, None),
        (193.4725, 3.35, 1.7847),
        (-36.736, 0.95, None),
        (-36.468, 1.45, 1.7725),
        (40.3314, 5.45, None),  # 25
        (-26.1119, 1.75, 1.7352),
        (-69.2496, d27, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
