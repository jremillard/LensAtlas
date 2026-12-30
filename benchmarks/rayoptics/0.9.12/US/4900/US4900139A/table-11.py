"""Projection television lens with a thin correction lens, 6 lenses, f = 111.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -9.964e-07, -4.344e-10, -1.037e-13, 1.695e-17, 1.831e-20, 2.021e-24),
    2: (0.0, -3.034e-07, -3.497e-10, -3.718e-14, -1.261e-17, 2.801e-20, -1.241e-24),
    7: (0.0, 6.027e-07, -1.651e-11, 5.166e-15, -6.497e-18, 6.405e-22, -7.613e-25),
    8: (0.0, 1.13e-07, 3.713e-13, -1.677e-14, -8.127e-19, 6.405e-22, -9.106e-25),
    11: (0.0, -3.187e-06, 2.489e-10, -2.606e-13, 1.321e-16, 7.036e-20, -4.831e-23),
    12: (0.0, -8.632e-07, 1.616e-10, -1.755e-14, 2.955e-18, 1.63e-22, -1.388e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (166.333, 9.0, 1.491),  # 1
    (-14321.009, 20.1, None),
    (-600.536, 6.0, 1.785),
    (132.672, 0.08, None),
    (134.262, 15.35, 1.589),  # 5
    (-132.733, 0.2, None),
    (171.218, 7.0, 1.491),
    (100.514, 1.2, None),
    (111.209, 19.45, 1.589),
    (-142.661, 55.75, None),  # 10
    (-68.468, 4.0, 1.491),
    (269.671, 18.73483, None),  # 12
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
