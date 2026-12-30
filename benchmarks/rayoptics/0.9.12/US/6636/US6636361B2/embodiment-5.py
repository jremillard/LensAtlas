"""Zoom projection lens, 12 elements, 33.5 to 39.9 mm, f/1.99 to 2.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19, d21, d29
    1: (14.12, 5.19, 9.13, 0.51, 10.5, 2.353835),
    2: (2.58, 5.2, 12.03, 9.14, 10.5, 2.348076),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.05131, -7.419e-07, 1.503e-09, -1.677e-11, 3.728e-14),
    20: (-2.598, -6.262e-07, -8.072e-10, 5.038e-12, -6.997e-15),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (150.0, 1.6, 1.583),  # 1
        (26.5322, 6.35, None),
        (-146.792, 1.5, 1.505),
        (39.089, 0.71, None),
        (36.117, 6.6, 1.742),  # 5
        (-308.034, d6, None),
        (54.151, 3.34, 1.792),
        (-1194.333, 0.29, None),
        (45.392, 5.32, 1.797),
        (-37.206, 1.35, 1.847),  # 10
        (395.048, d11, None),
        (-342.912, 2.4, 1.847),
        (-38.953, 0.95, 1.564),
        (25.682, d14, None),
        (-18.197, 1.45, 1.728),  # 15
        (53.613, 7.16, 1.497),
        (-27.615, 0.15, None),
        (-731.896, 5.03, 1.607),
        (-34.72, d19, None),
        (76.3942, 5.99, 1.743),  # 20
        (-71.438, d21, None),
        (0.0, 27.0, 1.516),
        (0.0, 0.0, None),
        (0.0, 0.2, 1.5),
        (0.0, 0.0, None),  # 25
        (0.0, 1.1, 1.52),
        (0.0, 0.0, None),
        (0.0, 1.2, 1.46),
        (0.0, d29, None),  # 29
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
