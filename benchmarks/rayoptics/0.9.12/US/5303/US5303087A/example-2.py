"""Camera lens, 7 elements, 90 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -1.952e-06, 6.801e-10, 2.532e-12),
    6: (0.0, -1.718e-06, 5.731e-10, 2.545e-12),
    12: (0.0, 3.424e-06, -1.292e-11, 1.899e-16),
    13: (0.0, 3.659e-06, 1.542e-10, 3.078e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (203.27, 5.0, 1.71299),  # 1
    (59.45, 65.0, None),
    (-139.45, 5.0, 1.80518),
    (-84.91, 43.0, None),
    (-146.29, 3.0, 1.49171),  # 5
    (-146.29, 55.0, None),
    (-69.93, 5.0, 1.72825),
    (197.91, 16.0, 1.65844),
    (-84.28, 0.5, None),
    (211.75, 14.0, 1.6968),  # 10
    (-148.66, 0.5, None),
    (-474.26, 5.0, 1.49171),
    (-474.26, 183.337157, None),  # 13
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
