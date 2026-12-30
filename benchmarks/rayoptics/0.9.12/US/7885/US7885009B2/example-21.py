"""Projection lens, 7 elements, 6.2 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (3.0975, 0.012541, -0.0021932, -2.692e-05, 2.136e-05, 6.4975e-06, 2.7751e-08, -1.1562e-07, -2.0856e-08, -1.1623e-09, 2.1241e-10, 8.3189e-11, -3.0606e-13, 2.6808e-12),
    2: (-1138401.0, 0.011279, -0.00066282, -0.00025233, -8.0203e-05, 2.1792e-05, 9.3111e-06, 4.7662e-07, -3.3828e-07, -1.2945e-07, -2.1756e-08, 2.052e-09, 4.2117e-09, -4.5874e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.87, 1.0, 1.491),  # 1
    (-1063.593, 2.86, None),
    (16.949, 0.8, 1.8348),
    (3.69, 0.2, None),
    (4.684, 2.0, 1.8467),  # 5
    (33.361, 2.45, None),
    (-6.759, 2.0, 1.834),
    (-5.04, 0.5, None),
    (-21.28, 0.8, 1.8467),
    (9.005, 2.5, 1.497),  # 10
    (-8.452, 1.0, None),
    (15.82, 2.5, 1.7725),
    (-20.89, 2.69, None),
    (0.0, 11.5, 1.9037),
    (0.0, 2.1, 1.5163),  # 15
    (0.0, 0.00474128, None),  # 16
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
