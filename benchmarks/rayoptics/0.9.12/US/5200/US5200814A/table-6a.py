"""Projection lens for a television tube, 84.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-17.822083, 9.6200438e-07, -2.2860192e-09, 7.5216228e-13, -7.5183611e-17),
    2: (4.3537569, -8.8163574e-07, -9.8732666e-10, 3.8056613e-13, -4.1792963e-17),
    3: (-56.912933, 1.4778507e-06, 2.1591005e-10, -4.7389959e-14, -1.5920805e-17),
    4: (-23.624878, 8.2483166e-07, -4.2019499e-11, 1.1675746e-13, -4.8150963e-17),
    8: (157.41711, 4.0271578e-07, 1.319058e-11, -1.4982471e-13, 4.1693026e-17),
    9: (-27.295013, 9.4030571e-07, 4.5176818e-10, -3.5836557e-13, 1.5429416e-16),
    10: (0.53007919, -3.4957948e-06, 3.5448675e-09, -2.3173867e-12, 7.137737e-16),
    13: (4.5813494, -2.3355796e-07, 1.18242e-10, -1.4486896e-14, 5.5873481e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (99.371, 8.874, 1.5889),  # 1
    (135.02, 18.997, None),
    (-271.78, 9.5, 1.49334),
    (-176.11, 0.5, None),
    (73.877, 30.0, 1.6228),  # 5
    (-78.0, 2.5, 1.79174),
    (-205.9, 13.3, None),
    (516.05, 7.2957, 1.49334),
    (-294.53, 30.113, None),
    (-51.543, 3.3421, 1.49334),  # 10
    (-50.132, 12.0, 1.44464),
    (0.0, 13.4, 1.53983),
    (-341.28, 0.0, None),  # 13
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
