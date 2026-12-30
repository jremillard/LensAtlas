"""Projection television lens fully corrected for color, 6 lenses, f = 99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.3258, -4.2555e-07, -4.9543e-10, 2.648e-13, -2.0345e-16, 6.1635e-20, -1.2486e-23),
    2: (0.0, -5.2887e-07, -2.3905e-10, 6.0365e-14, 6.6225e-17, -5.4544e-20, 1.1586e-23),
    4: (0.0, -2.2688e-08, 1.8679e-11, -5.2303e-14, -2.0711e-17, 9.08e-21, -1.5468e-24),
    7: (0.0, -2.0618e-07, 7.8774e-10, -4.2344e-13, 1.1201e-16, -2.4723e-20, 3.9342e-24),
    8: (0.0, 7.7243e-07, 6.852e-10, -2.1054e-14, -1.5621e-16, 5.4388e-20, -7.0704e-24),
    9: (0.0, -1.9224e-06, 1.0054e-10, -5.1595e-14, 7.0329e-17, 5.1214e-20, -4.2912e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (79.7613, 20.0, 1.49354),  # 1
    (-669.9136, 4.6902, None),
    (-116.8472, 7.0, 1.59495),
    (1056.402, 23.6442, None),
    (70.9138, 28.0, 1.64128),  # 5
    (-124.5127, 0.5, None),
    (-105.1656, 8.23, 1.59495),
    (-269.9804, 55.3717, None),
    (-59.4288, 5.75, 1.49354),
    (-58.0, 8.0, 1.429),  # 10
    (0.0, 5.75, 1.537),
    (0.0, -0.0002, None),  # 12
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
