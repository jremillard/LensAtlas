"""Zoom lens, 23 elements, 16.5 to 50 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30
EPD = 0.83  # no value depends on it

POSITIONS = {  # d17, d24, d29
    1: (2.51, 20.04, 18.4),
    2: (19.44, 15.62, 5.89),
    3: (35.17, 2.78, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.72134e-06, 1.57275e-09, -1.96194e-13, -4.85686e-17, 8.85842e-19),
    10: (0.0, 3.04914e-07, 2.52809e-12, -2.08997e-13, -2.68841e-16, 2.7379e-19),
}  # fmt: skip


def rows(d17, d24, d29):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (51.92985, 2.5, 1.772499),  # 1
        (29.88642, 12.00219, None),
        (52.13323, 2.2, 1.772499),
        (30.12938, 20.16506, None),
        (-52.82257, 2.1, 1.59349),  # 5
        (167.6165, 1.50077, None),
        (78.33726, 5.17223, 1.95906),
        (301.30464, 2.58694, None),
        (341.97214, 8.96281, 1.48749),
        (-64.45386, 5.63644, None),  # 10
        (-180.84611, 2.0, 1.84666),
        (50.3723, 12.05738, 1.48749),
        (-124.58163, 0.15, None),
        (153.55458, 11.44869, 1.496999),
        (-54.82638, 0.15, None),  # 15
        (53.05764, 6.55555, 1.772499),
        (217.84264, d17, None),
        (102.48573, 1.3, 1.754998),
        (22.61954, 4.91271, None),
        (-76.44908, 1.3, 1.496999),  # 20
        (21.79356, 4.79073, 1.784696),
        (-358.93378, 2.62364, None),
        (-31.43554, 1.3, 1.834),
        (589.243, d24, None),
        (320.70801, 4.13842, 1.729157),  # 25
        (-41.68507, 0.4, None),
        (46.30703, 5.35843, 1.496999),
        (-35.6638, 1.5, 1.834),
        (340.90816, d29, None),
        (0.0, 1.99042, None),  # 30
        (80.6851, 4.04751, 1.496999),
        (-43.3163, 7.64423, None),
        (-31.57645, 4.29802, 1.808095),
        (-22.00956, 1.2, 1.816),
        (-73.29677, 9.48483, None),  # 35
        (-42.54041, 3.86902, 1.48749),
        (-28.22868, 2.00209, None),
        (-158.21986, 4.37862, 1.48749),
        (-41.59678, 2.55485, None),
        (109.40282, 5.46894, 1.496999),  # 40
        (-24.67025, 1.2, 2.0033),
        (-79.89978, 39.98, None),  # 42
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
