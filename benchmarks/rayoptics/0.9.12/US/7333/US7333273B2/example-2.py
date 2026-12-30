"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d16, d21
    1: (31.7472, 3.0903, 9.7979, 38.49979),
    2: (8.6014, 7.7851, 5.1106, 51.28371),
    3: (1.1, 11.3819, 1.5, 65.74118),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.00718e-05, 1.56467e-08, -4.55652e-11, 9.30745e-14),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (74.981, 1.0, 1.51823),  # 1
        (18.9515, 0.15, 1.55389),
        (17.0398, 8.0792, None),
        (-93.0897, 1.0, 1.51633),
        (30.6538, 5.3426, None),  # 5
        (43.2507, 2.5593, 1.717362),
        (133.4367, d7, None),
        (92.6644, 2.5, 1.51823),
        (-36.667, 0.1, None),
        (19.6861, 3.5, 1.51823),  # 10
        (-37.9326, 1.0, 1.74077),
        (129.7648, d12, None),
        (0.0, 1.923, None),
        (-42.8152, 3.0, 1.80518),
        (-13.8958, 1.0, 1.7725),  # 15
        (40.6606, d16, None),
        (-101.5211, 2.4781, 1.51633),
        (-19.8792, 0.1, None),
        (74.2885, 4.4863, 1.51633),
        (-15.6848, 1.0, 1.80518),  # 20
        (-37.5298, d21, None),  # 21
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
