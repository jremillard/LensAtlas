"""Zoom lens, 5 elements, 36 to 66.7 mm, f/5.5 to 7.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (13.0654, 10.20359),
    2: (6.9978, 25.95616),
    3: (3.8013, 41.22465),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-29.895477, -7.9568e-05, -3.47716e-06, 1.18798e-07, -3.03034e-09),
    8: (3.36662, -8.55497e-06, -6.66297e-11, -2.41659e-09, 1.27578e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-14.6948, 2.3661, 1.754),  # 1
        (-33.6339, 0.0, None),
        (10.3686, 2.2313, 1.508),
        (14.0592, 1.8556, None),
        (34.54439, 2.6462, 1.491),  # 5
        (-15.0073, d6, None),
        (-62.423, 3.0, 1.491),
        (-23.39927, 4.6983, None),
        (-11.5845, 1.0, 1.636),
        (-267.0023, d10, None),  # 10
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
