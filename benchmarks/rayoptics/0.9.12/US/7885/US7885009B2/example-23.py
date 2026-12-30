"""Projection lens, 8 elements, 6.2 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.7985, 0.013744, -0.0026965, -1.6015e-05, 5.2195e-05, 1.9419e-06, -8.5339e-07, -9.2298e-08, 2.3404e-09, 2.4116e-09, 3.2152e-10, 1.7211e-11, -1.7567e-11, 9.8696e-13),
    2: (157849.0, 0.015492, -0.0037596, 0.0010268, -0.00016137, -1.542e-05, 5.5487e-06, 9.8813e-07, -2.1264e-08, -3.2452e-08, -2.1545e-09, 1.3243e-09, 5.16e-10, -4.2587e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.218, 1.6, 1.491),  # 1
    (-1589.234, 2.5, None),
    (13.628, 2.0, 1.8467),
    (-29.306, 0.2, None),
    (-35.554, 0.8, 1.834),  # 5
    (4.189, 0.2, None),
    (6.208, 1.8, 1.575),
    (-24.027, 0.5, None),
    (-6.585, 4.0, 1.834),
    (-5.43, 2.51, None),  # 10
    (388.429, 0.8, 1.8467),
    (10.198, 3.0, 1.497),
    (-12.171, 0.1, None),
    (10.65, 3.2, 1.4875),
    (-43.434, 3.14, None),  # 15
    (0.0, 8.6, 1.9037),
    (0.0, 2.1, 1.5163),
    (0.0, 0.002029681, None),  # 18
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
