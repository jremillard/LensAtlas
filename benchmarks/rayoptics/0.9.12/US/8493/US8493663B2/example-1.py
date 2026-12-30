"""Wide-angle lens, 20 elements, 11.1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.56  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 2.027e-06, -7.383e-10, 4.952e-13, -1.116e-16),
    30: (0.0, -3.296e-07, 2.974e-10, -7.255e-13, -5.266e-16),
    31: (0.0, 4.741e-06, 1.886e-09, 1.23e-12, -3.165e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (122.38, 6.0, 1.834),  # 1
    (89.84, 10.23, None),
    (164.87, 9.95, 1.497),
    (1248.23, 0.1, None),
    (75.23, 3.5, 1.806),  # 5
    (38.6, 10.11, None),
    (82.42, 3.0, 1.773),
    (28.95, 11.81, None),
    (0.0, 2.2, 1.773),
    (39.76, 9.07, None),  # 10
    (-166.87, 8.14, 1.648),
    (-31.12, 2.5, 1.773),
    (-221.76, 13.68, None),
    (-76.28, 2.7, 1.808),
    (43.58, 14.47, 1.74),  # 15
    (-90.1, 0.1, None),
    (88.22, 11.15, 1.654),
    (-79.4, 60.76, None),
    (40.83, 6.63, 1.596),
    (-31.64, 3.19, 1.757),  # 20
    (15.71, 6.81, 1.699),
    (67.33, 11.79, None),
    (43.69, 5.74, 1.487),
    (-45.51, 1.8, 1.883),
    (36.68, 10.55, 1.497),  # 25
    (-22.73, 0.1, None),
    (-29.12, 1.9, 1.883),
    (38.72, 7.63, 1.729),
    (-131.39, 0.1, None),
    (118.27, 7.61, 1.583),  # 30
    (-48.77, 0.1, None),
    (238.4, 11.58, 1.497),
    (-37.31, 2.5, None),
    (0.0, 43.0, 1.517),
    (0.0, 5.0, None),  # 35
    (0.0, 23.0, 1.805),
    (0.0, 6.51, None),  # 37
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
