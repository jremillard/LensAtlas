"""Projection television lens with liquid cooling, 90.1 mm F/1, lens 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.205306, -3.49264e-07, -7.51764e-10, 2.98572e-13, -3.16781e-17),
    2: (1.5, -8.62273e-07, 4.44555e-10, -1.3602e-13, 2.95057e-17),
    3: (8.0, 2.63183e-06, 3.36531e-10, -2.58187e-13, 4.36505e-17),
    4: (8.34, 2.02573e-06, -2.24606e-10, 2.83556e-14, -1.05e-17),
    7: (0.0, -5.4563e-07, -1.2545e-10, 1.70354e-14, -1.41437e-17),
    8: (0.0, -1.02404e-06, 2.45508e-10, -1.4492e-13, 1.38124e-17),
    9: (-15.3, -7.06392e-08, 2.06151e-09, -1.30794e-12, 7.28924e-17),
    10: (0.0, 1.58758e-06, 2.05252e-09, -9.15005e-13, 5e-17),
    11: (0.0, -1.82729e-06, 1.68806e-09, -1.07491e-12, 3.50966e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (110.91, 8.874, 1.49334),  # 1
    (393.88, 17.431, None),
    (-562.36, 9.2, 1.49334),
    (-339.15, 7.8423, None),
    (76.594, 22.7, 1.59137),  # 5
    (-235.0, 2.08, None),
    (-270.0, 4.0, 1.5884),
    (-450.0, 10.3, None),
    (18535.0, 8.4, 1.49334),
    (-400.0, 29.5, None),  # 10
    (-55.499, 3.405, 1.49334),
    (-58.0, 11.49, 1.44704),
    (0.0, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 14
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
