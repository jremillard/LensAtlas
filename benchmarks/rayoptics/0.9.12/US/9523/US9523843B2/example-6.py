"""Zoom lens, 21 elements, 18.561 to 291.425 mm, f/3.58 to 5.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d15, d23, d29, d36
    1: (2.157, 33.3636, 3.4682, 11.8383, 38.916514),
    2: (53.01, 11.3036, 9.643, 2.6629, 74.051496),
    3: (76.2522, 2.0, 9.6246, 1.0, 87.447158),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.8822e-06, -2.2935e-11, -2.3528e-11, 9.2157e-14),
    24: (0.0, 4.3278e-06, 1.8846e-09, 0.0, 0.0),
    30: (0.0, -1.3617e-05, -3.5586e-10, 1.8308e-11, -1.8679e-13),
}  # fmt: skip


def rows(d5, d15, d23, d29, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (175.6056, 2.2, 1.834),  # 1
        (67.4302, 8.8, 1.49782),
        (-587.7848, 0.1, None),
        (72.271, 6.45, 1.59319),
        (1826.1388, d5, None),  # 5
        (84.7687, 0.1, 1.55389),
        (73.9375, 1.2, 1.834807),
        (17.1873, 6.95, None),
        (-36.9822, 1.0, 1.816),
        (77.9263, 0.15, None),  # 10
        (36.6346, 5.3, 1.784723),
        (-36.6346, 0.8, None),
        (-26.1991, 1.0, 1.816),
        (63.7396, 2.05, 1.80809),
        (-643.2706, d15, None),  # 15
        (0.0, 1.0, None),
        (65.8365, 3.4, 1.59319),
        (-50.1546, 0.1, None),
        (65.6817, 2.45, 1.48749),
        (-154.9743, 0.1, None),  # 20
        (46.7333, 4.2, 1.48749),
        (-35.7833, 1.0, 1.80809),
        (-191.9318, d23, None),
        (-57.2966, 0.2, 1.55389),
        (-59.725, 0.9, 1.696797),  # 25
        (28.51, 2.15, 1.72825),
        (91.9976, 4.1402, None),
        (-32.8954, 1.0, 1.729157),
        (-144.3315, d29, None),
        (6427.1919, 4.65, 1.58913),  # 30
        (-27.3818, 0.1, None),
        (31.4776, 5.85, 1.48749),
        (-43.7539, 1.45, None),
        (-113.5897, 1.0, 1.882997),
        (20.3481, 5.3, 1.548141),  # 35
        (-709.1453, d36, None),  # 36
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
