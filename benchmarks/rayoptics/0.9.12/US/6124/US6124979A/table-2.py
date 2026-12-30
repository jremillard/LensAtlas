"""Wide projection lens for a liquid crystal television, 21.9 mm, F/1.35, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 545.0  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (8.100062, 9.5148507e-06, -5.5517724e-09, 2.6105671e-12, -9.5084573e-16),
    2: (3.530663, 9.4269508e-06, -5.1512821e-09, -9.4842623e-13, 5.6889401e-16),
    18: (-63.095383, -1.9257495e-05, 1.1970556e-08, 7.759628e-12, -9.611232e-15),
    19: (0.6470599, 8.946924e-06, 1.230832e-08, -1.3320458e-11, 1.1259568e-14),
    20: (1.5147657, 5.08002e-05, -6.9219197e-08, 5.3315907e-11, -2.1057202e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (147.96, 4.55, 1.49345),  # 1
    (83.094, 13.427, None),
    (71.1, 3.0, 1.51877),
    (25.86, 9.0, None),
    (35.14, 3.0, 1.51877),  # 5
    (20.5, 14.604, None),
    (-79.136, 2.7, 1.51877),
    (500.0, 0.7176, None),
    (43.0, 5.7, 1.8553),
    (-1000.0, 1.309, None),  # 10
    (2500.27, 4.9, 1.83945),
    (-49.917, 9.431, None),
    (-27.0, 3.0, 1.8553),
    (30.5, 18.0, 1.69988),
    (-37.0, 6.114, None),  # 15
    (48.6, 17.5, 1.62293),
    (-100.0, 8.989, None),
    (250.0, 8.7, 1.49345),
    (-39.0, 8.795, None),
    (-49.0, 3.3, 1.49345),  # 20
    (210.0, 0.0, 1.44712),
    (0.0, 3.24, 1.44712),
    (0.0, 0.9, 1.51877),
    (0.0, 5.5, 1.44712),
    (0.0, 4.1, 1.46624),  # 25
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
