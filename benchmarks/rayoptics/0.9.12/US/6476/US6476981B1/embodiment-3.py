"""Projection television lens with plastic aspheres, 11.76 mm F/3, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 858.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-74.16547, 3.579802e-05, -8.620212e-08, 1.261877e-10, -6.618258e-14, -1.028724e-17, 2.355187e-20),
    2: (-34.29799, 3.838772e-05, -1.30604e-07, 2.414667e-10, -1.70069e-13, -2.008478e-18, 3.566405e-20),
    17: (-60.25486, 5.558487e-06, -1.878464e-07, -3.556067e-10, 2.650949e-12, -7.783328e-15, 1.282689e-17),
    18: (1.516725, 7.666106e-06, -8.713579e-08, -6.730022e-10, 3.496107e-12, -8.021339e-15, 9.377634e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-983.365, 4.0, 1.491),  # 1
    (653.741, 0.2499424, None),
    (36.94893, 2.1, 1.834807),
    (19.97813, 11.22461, None),
    (-475.8158, 7.07271, 1.651597),  # 5
    (38.10695, 12.69479, None),
    (303.8669, 17.00057, 1.834807),
    (20125.23, 15.03549, None),
    (29.67926, 3.0, 1.846659),
    (103.5221, 4.459065, None),  # 10
    (0.0, 16.34328, None),
    (-22.87292, 1.499737, 1.84666),
    (22.57837, 5.2, 1.816),
    (-60.01505, 2.294606, None),
    (37.30937, 8.0, 1.788),  # 15
    (-54.73622, 0.2497811, None),
    (68.30609, 2.5, 1.491),
    (-124.9488, 4.937, None),
    (0.0, 26.0, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.74, 1.471693),
    (0.0, 1.562915, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
