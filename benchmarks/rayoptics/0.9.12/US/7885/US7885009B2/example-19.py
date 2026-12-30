"""Projection lens, 7 elements, 6.4 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00046844, -6.5699e-05, 2.554e-06, -7.7769e-08),
    4: (0.0, -0.00035489, -0.000106, 5.361e-07, -2.9771e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.594, 0.65, 1.7859),  # 1
    (4.352, 1.675, None),
    (29.643, 0.75, 1.8061),
    (5.495, 0.557, None),
    (16.773, 5.077, 1.699),  # 5
    (-10.786, 2.017, None),
    (0.0, 2.4, None),
    (0.0, 0.691, None),
    (-25.343, 4.984, 1.834),
    (-10.158, 3.962, None),  # 10
    (0.0, 0.6, 1.8467),
    (9.181, 3.696, 1.4875),
    (-14.207, 1.602, None),
    (17.841, 2.641, 1.755),
    (-65.1, 1.071, None),  # 15
    (0.0, 11.5, 1.9037),
    (0.0, 1.5, None),
    (0.0, 2.1, 1.5163),
    (0.0, -0.0003002059, None),  # 19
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
