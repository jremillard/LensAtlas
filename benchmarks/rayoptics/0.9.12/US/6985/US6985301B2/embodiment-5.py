"""Zoom lens, 11 elements, 5.025 to 14.591 mm, f/2.86 to 3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d10, d11, d14, d19, d23
    1: (13.09065, 1.08532, 1.4983, 6.25187, 2.98313, 0.9988),
    2: (6.92383, 7.23276, 1.58181, 7.19284, 1.97062, 0.99552),
    3: (1.49503, 12.68085, 8.24855, 1.29853, 1.18651, 0.99868),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00037982, -4.3853e-07, 5.6902e-09),
    3: (0.0, -0.00013553, -3.6036e-07, 2.4619e-09),
    8: (0.0, -2.3232e-06, 7.9862e-08, 2.5004e-08),
    17: (0.0, -8.274e-05, -2.7423e-05, 9.8465e-08),
}  # fmt: skip


def rows(d5, d10, d11, d14, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-10.5132, 10.8, 1.5254),  # 1
        (0.0, 0.5, None),
        (534.146, 0.7, 1.7432),
        (9.0, 2.2, 1.84666),
        (25.4736, d5, None),  # 5
        (-26.2943, 1.5631, 1.72916),
        (-11.3423, 0.15, None),
        (9.2254, 2.4901, 1.58313),
        (-14.702, 0.7, 1.84666),
        (83.9613, d10, None),  # 10
        (0.0, d11, None),
        (-9.216, 0.7, 1.51742),
        (6.5013, 1.4, 1.7725),
        (33.6122, d14, None),
        (-79.6503, 1.5971, 1.72916),  # 15
        (-12.6716, 0.15, None),
        (9.645, 2.4915, 1.58313),
        (-21.2876, 0.7, 1.84666),
        (2346.3639, d19, None),
        (0.0, 1.2231, 1.54771),  # 20
        (0.0, 0.6795, None),
        (0.0, 0.5096, 1.51633),
        (0.0, d23, None),  # 23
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
