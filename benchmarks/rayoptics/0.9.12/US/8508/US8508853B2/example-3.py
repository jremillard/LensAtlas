"""Projection lens, 5 elements, 1 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.3635, -0.0516983, -0.941955, -0.4213, 3.45957, 0.198249, -2.52801, -5.3366, 0.454411, 1.56875, 13.6346, 18.987, -49.0097, 14.9209, 0.505267),
    2: (-0.7498, -0.141224, -0.702553, -2.00332, 2.69913, 7.99458, 0.826035, -4.63836, -23.4827, -68.5232, -158.87, 113.066, 1022.63, 2317.57, -5416.19),
    4: (0.0, 0.0, 0.140508, -1.10938, 3.98354, -3.41692, -7.57438, 18.6016, -9.81159, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.0, 0.151961, 0.0467, -0.953845, 3.37556, 0.213635, -11.3349, 12.3288, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.949, 0.158, 1.491),  # 1
    (0.396, 1.659, None),
    (0.0, 0.42, None),
    (7.727, 0.368, 1.491),
    (-1.169, 1.179, None),  # 5
    (2.785, 0.338, 1.6),
    (-2.08, 0.005, None),
    (-68.138, 0.06, 1.8),
    (1.115, 0.216, None),
    (1.599, 0.331, 1.6),  # 10
    (-4.12, 0.47, None),
    (0.0, 1.365, 1.5163),
    (0.0, 0.0004637163, None),  # 13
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
