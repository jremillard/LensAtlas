"""Zoom lens, 14 elements, 17.55 to 52.7 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.88  # no value depends on it

POSITIONS = {  # d5, d12, d18, d25
    1: (42.2967, 1.35, 14.9747, 38.59997),
    2: (12.655, 15.8828, 9.1292, 42.38029),
    3: (1.75, 26.9772, 2.9945, 50.7536),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 4.0515e-06, 1.8073e-10, 8.7562e-12, -1.3557e-14, 9.7404e-18),
    6: (0.0, -1.7303e-06, 6.5544e-10, 9.4494e-13, 0.0, 0.0),
    11: (0.0, 1.8401e-06, -2.1686e-10, 1.0549e-12, -2.048e-15, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (75.2416, 2.5, 1.744429),  # 1
        (24.4203, 22.9869, None),
        (-73.2333, 1.3, 1.49782),
        (67.4284, 3.802, 1.80518),
        (191.7932, d5, None),  # 5
        (124.3238, 5.0, 1.6779),
        (-96.4073, 0.1, None),
        (73.8388, 1.0, 1.84666),
        (28.7333, 5.2894, 1.618),
        (214.2545, 5.391, None),  # 10
        (50.1522, 5.3179, 1.744429),
        (-423.1456, d12, None),
        (0.0, 1.2, None),
        (386.2371, 3.9848, 1.84666),
        (-24.4665, 1.0, 1.804),  # 15
        (135.0147, 1.9, None),
        (-33.8942, 1.0, 1.804),
        (102.3985, d18, None),
        (-295.8454, 5.0, 1.618),
        (-29.594, 0.1, None),  # 20
        (251.4924, 3.0, 1.618),
        (-69.5799, 0.1, None),
        (48.1915, 5.0395, 1.49782),
        (-33.1614, 1.0, 1.84666),
        (1010.0399, d25, None),  # 25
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
