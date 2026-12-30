"""Zoom lens, 11 elements, 4.161 to 55.932 mm, f/1.47 to 1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.5, 23.908, 7.9542, 2.0108, 0.4024561),
    2: (17.811, 6.597, 4.0352, 5.9298, 0.4004306),
    3: (21.56, 2.848, 6.2289, 3.7361, 0.3945828),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 1.76026e-05, 5.47769e-07, -1.83782e-07, 1.99482e-09),
    11: (0.0, -0.000221404, -1.72418e-06, 2.75784e-08, -6.79334e-10),
    12: (0.0, 0.000171017, -2.36394e-06, 8.95789e-08, -1.35203e-09),
    15: (0.0, -0.000118887, -1.91761e-06, 5.59757e-08, -1.29318e-09),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (56.317, 1.38, 1.84666),  # 1
        (27.817, 8.28, 1.62041),
        (-301.3, 0.23, None),
        (24.864, 4.95, 1.6968),
        (73.699, d5, None),  # 5
        (75.634, 0.92, 1.7725),
        (6.711, 3.85, None),
        (-10.55, 0.92, 1.66547),
        (8.133, 2.88, 1.80518),
        (0.0, d10, None),  # 10
        (8.685, 4.26, 1.66547),
        (-19.013, 1.15, None),
        (27.094, 0.92, 1.84666),
        (8.272, d14, None),
        (11.192, 4.37, 1.60602),  # 15
        (-7.92, 0.92, 1.80518),
        (-15.79, d17, None),
        (0.0, 4.0, 1.51633),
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
