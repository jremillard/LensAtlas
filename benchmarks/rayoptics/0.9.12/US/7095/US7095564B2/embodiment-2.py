"""Zoom lens, 10 elements, 4.427 to 20.339 mm, f/3.49 to 4.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21
    1: (1.0, 8.857, 6.436, 7.216, 0.7995888),
    2: (6.885, 3.532, 3.449, 10.186, 0.8004823),
    3: (14.591, 1.735, 1.0, 12.605, 0.7998345),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000130534, -2.8807e-06, 5.2741e-08, -6.2112e-10),
    13: (0.0, -0.000432322, -6.99562e-06, 1.41453e-07, -1.61459e-08),
    19: (0.0, 0.000857178, 1.44663e-05, 7.86658e-07, 5.51649e-09),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (34.44, 1.0, 1.84666),  # 1
        (18.209, 2.76, 1.60311),
        (59.659, 0.1, None),
        (22.436, 2.14, 1.835),
        (76.003, d5, None),  # 5
        (39.87, 0.85, 1.835),
        (4.581, 2.17, None),
        (-19.304, 0.8, 1.835),
        (10.304, 0.43, None),
        (9.37, 1.96, 1.80518),  # 10
        (-30.846, d11, None),
        (0.0, d12, None),
        (5.898, 2.72, 1.58913),
        (-26.842, 0.22, None),
        (17.449, 1.91, 1.48749),  # 15
        (-11.553, 0.8, 1.8061),
        (5.241, 0.22, None),
        (6.038, 2.2, 1.58913),
        (-16.584, d19, None),
        (0.0, 0.9, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
