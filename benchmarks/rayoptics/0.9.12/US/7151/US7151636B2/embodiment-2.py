"""Projection zoom lens, 13 elements, 28.82 to 34.43 mm, f/1.8 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d14, d17, d22, d27
    1: (4.86, 8.34, 1.85, 8.57, 0.5, 6.031708),
    2: (3.37, 5.82, 3.68, 8.38, 2.87, 6.036783),
    3: (1.87, 2.5, 5.8, 7.95, 6.0, 6.038963),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-9.785724, 1.117266e-06, 2.767939e-09, -1.361241e-11, 2.009707e-14),
}  # fmt: skip


def rows(d7, d12, d14, d17, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-1000.0, 3.12, 1.77583),  # 1
        (-75.204, 0.3, 1.5716),
        (-52.577, 0.15, None),
        (95.547, 1.5, 1.72355),
        (22.798, 5.43, None),  # 5
        (-47.47, 1.5, 1.83007),
        (143.093, d7, None),
        (-466.401, 2.77, 1.82288),
        (-49.985, 0.15, None),
        (32.665, 1.5, 1.487),  # 10
        (22.659, 3.2, 1.83364),
        (53.494, d12, None),
        (25.138, 3.72, 1.487),
        (-177.5, d14, None),
        (0.0, 2.04, None),  # 15
        (104.736, 1.5, 1.66301),
        (19.977, d17, None),
        (-13.506, 1.5, 1.79814),
        (82.46, 6.03, 1.59085),
        (-19.28, 0.52, None),  # 20
        (-2066.276, 5.05, 1.78),
        (-32.904, d22, None),
        (66.123, 4.5, 1.80841),
        (-132.913, 1.82, None),
        (0.0, 41.5, 1.62299),  # 25
        (0.0, 2.6, 1.51633),
        (0.0, d27, None),  # 27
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
