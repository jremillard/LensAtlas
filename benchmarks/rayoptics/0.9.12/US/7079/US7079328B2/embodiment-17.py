"""Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d11, d13
    1: (11.8478, 3.0, 3.0702),
    2: (6.7318, 4.2371, 6.9491),
    3: (2.0, 7.7149, 8.2032),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00042589, -1.7596e-06, 1.3861e-08),
    9: (0.0, -0.00036948, -7.2199e-07, -2.2995e-06),
    11: (0.0, 0.0010175, 2.5026e-06, 3.6653e-08),
    15: (0.0, 0.00093996, -1.6153e-05, 2.5735e-07),
}  # fmt: skip


def rows(d5, d11, d13):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-11.81, 11.0, 1.5091),  # 1
        (0.0, 0.78, None),
        (-7.63, 1.1, 1.744),
        (7.85, 2.11, 1.6889),
        (-20.65, d5, None),  # 5
        (6.33, 2.04, 1.5163),
        (-97.15, 0.1, None),
        (0.0, 1.4, None),
        (6.95, 1.97, 1.4875),
        (-14.09, 1.1, 1.7552),  # 10
        (48.49, d11, None),
        (39.94, 1.3, 1.7552),
        (4.42, d13, None),
        (35.19, 2.3, 1.6727),
        (-7.17, 0.1, None),  # 15
        (0.0, 1.2, 1.5163),
        (0.0, 1.34, 1.5477),
        (0.0, 0.3, None),
        (0.0, 0.75, 1.5163),
        (0.0, 1.19, None),  # 20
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
