"""Zoom lens, 17 elements, 29.379 to 131.192 mm, f/4.65 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d18, d24, d34
    1: (0.904, 17.107, 14.907, 4.254, 38.93913),
    2: (13.243, 9.933, 6.289, 2.808, 61.47527),
    3: (30.063, 4.512, 1.0, 1.0, 82.53466),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    33: (0.0, -5.1715e-06, 1.0745e-08, 1.5928e-11, -6.8475e-15),
}  # fmt: skip


def rows(d6, d14, d18, d24, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (275.212, 1.1, 1.80518),  # 1
        (88.6146, 0.875, None),
        (92.1584, 6.77, 1.6583),
        (-238.727, 0.12, None),
        (49.1163, 5.03, 1.497),  # 5
        (151.0029, d6, None),
        (168.9757, 1.1, 1.81554),
        (22.0975, 4.9029, None),
        (-534.9234, 1.1, 1.7859),
        (45.143, 0.15, None),  # 10
        (32.754, 3.85, 1.84666),
        (188.2317, 0.626, None),
        (1765.2482, 1.1, 1.734),
        (87.7367, d14, None),
        (-18.7475, 1.1, 1.58267),  # 15
        (68.5179, 2.35, 1.80518),
        (-46.7268, 1.65, None),
        (0.0, d18, None),
        (102.5939, 3.09, 1.618),
        (-64.8356, 0.12, None),  # 20
        (31.2917, 5.75, 1.51823),
        (-35.6773, 0.415, None),
        (-34.277, 1.85, 1.80518),
        (382.8081, d24, None),
        (43.738, 7.6, 1.51602),  # 25
        (-90.8442, 2.9322, None),
        (42.2201, 1.25, 1.83481),
        (19.4966, 1.0293, None),
        (25.2414, 4.0, 1.617),
        (200.0658, 0.75, None),  # 30
        (1099.631, 5.6, 1.56732),
        (-21.5864, 0.3637, None),
        (-20.7789, 1.35, 1.788),
        (-851.0572, d34, None),  # 34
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
