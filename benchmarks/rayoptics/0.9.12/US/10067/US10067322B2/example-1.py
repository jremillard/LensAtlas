"""Camera lens, 12 elements, 34.3 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d15, d23
    1: (5.31, 8.44, 39.05),
    2: (4.83, 8.19, 39.78),
    3: (4.42, 7.97, 40.41),
    4: (3.33, 7.34, 42.13),
    5: (1.4, 6.08, 45.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -3.12577e-06, -1.15654e-09, -8.46367e-12, 1.42353e-14, -1.0663e-17),
    22: (0.0, -6.95173e-06, -4.24366e-10, -8.48206e-12, 8.67675e-15, 0.0),
}  # fmt: skip


def rows(d10, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (182.363, 2.87, 1.6727),  # 1
        (33.914, 7.8, None),
        (130.344, 2.45, 1.58144),
        (47.887, 4.4, None),
        (94.747, 3.26, 2.001),  # 5
        (411.908, 0.28, None),
        (68.084, 3.45, 1.58313),
        (36.999, 4.44, None),
        (62.119, 5.32, 1.91082),
        (-1298.618, d10, None),  # 10
        (36.777, 5.61, 1.83481),
        (487.292, 4.42, None),
        (72.572, 1.62, 1.59522),
        (129.103, 1.47, 1.74),
        (27.831, d15, None),  # 15
        (0.0, 7.59, None),
        (-18.774, 1.6, 1.84666),
        (583.408, 5.42, 1.91082),
        (-38.067, 0.47, None),
        (89.125, 7.25, 1.59522),  # 20
        (-34.835, 0.15, None),
        (-86.069, 3.39, 1.854),
        (-42.302, d23, None),  # 23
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
print(json.dumps(out))
