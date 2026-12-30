"""Projection lens, 8 elements, 6 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.0, 0.019588, -0.0049827, 0.00024413, 5.9265e-05, -1.0185e-06, -1.1003e-06, -7.2421e-08, 8.3668e-09, 2.6983e-09, 2.2473e-10, -7.4684e-12, -1.9011e-11, 1.7363e-12),
    2: (-1.0, 0.019191, -0.0051422, 0.00088385, -0.00011695, -8.8397e-06, 4.643e-06, 5.9892e-07, -9.0173e-08, -4.1461e-08, -3.4133e-09, 1.0835e-09, 4.4459e-10, -6.5512e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.278, 0.8, 1.491),  # 1
    (-16.868, 5.938, None),
    (-108.889, 2.0, 1.8467),
    (-11.021, 0.25, None),
    (-5.87, 0.8, 1.834),  # 5
    (6.476, 0.2, None),
    (9.587, 1.8, 1.575),
    (-19.534, 0.242, None),
    (431.562, 5.0, 1.834),
    (-7.366, 5.1, None),  # 10
    (22612.635, 0.8, 1.8467),
    (8.989, 3.0, 1.497),
    (-14.934, 0.1, None),
    (12.515, 2.3, 1.4875),
    (-33.06, 2.5, None),  # 15
    (0.0, 11.5, 1.9037),
    (0.0, 2.1, 1.5163),
    (0.0, 0.199, None),
    (0.0, 0.001286833, None),  # 19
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
