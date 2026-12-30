"""Zoom lens for a projector, 12 elements, 36.76 to 43.75 mm, f/2 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d14, d16, d21, d25
    1: (9.95, 9.51, 1.29, 10.93, 0.64, 0.9423),
    2: (6.33, 9.47, 2.48, 10.1, 3.95, 0.924),
    3: (3.19, 9.41, 3.72, 8.95, 7.06, 0.9228),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (1.02205, 3.71292e-06, -1.07669e-09, 2.74411e-11, -5.70083e-14),
}  # fmt: skip


def rows(d6, d12, d14, d16, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (120.353, 3.73, 1.69948),  # 1
        (-169.762, 0.19, None),
        (84.551, 1.6, 1.4983),
        (23.562, 7.69, None),
        (-38.624, 1.34, 1.6612),  # 5
        (-423.26, d6, None),
        (-97.262, 2.18, 1.77582),
        (-41.993, 0.19, None),
        (50.151, 3.02, 1.83876),
        (-192.094, 1.14, None),  # 10
        (-49.451, 1.22, 1.57795),
        (2571.083, d12, None),
        (46.955, 3.89, 1.69948),
        (-61.758, d14, None),
        (-2083.725, 0.96, 1.60678),  # 15
        (24.233, d16, None),
        (-17.835, 1.54, 1.70386),
        (138.846, 8.28, 1.4983),
        (-23.768, 0.19, None),
        (-132.386, 6.61, 1.58522),  # 20
        (-34.872, d21, None),
        (74.977, 6.06, 1.74753),
        (-122.769, 15.36, None),
        (0.0, 37.47, 1.51805),
        (0.0, d25, None),  # 25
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
