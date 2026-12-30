"""Projection lens for a television tube, 86.16 mm, F/0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.326, -7.128e-07, -1.678e-11, -4.786e-14, -1.534e-18),
    4: (-5.183, -1.335e-07, -6.192e-12, 4.477e-15, 1.575e-18),
    6: (0.01, -5.7e-07, -1.348e-10, 1.831e-14, 1.097e-17),
    7: (-5.599, -1.224e-05, 9.949e-09, -5.961e-12, 1.8e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (93.86, 12.84, 1.492),  # 1
    (21986.96, 43.32, None),
    (125.08, 26.3, 1.492),
    (-102.57, 0.33, None),
    (186.4, 9.24, 1.492),  # 5
    (1566.49, 36.72, None),
    (-38.11, 2.0, 1.492),
    (0.0, 0.07, None),
    (0.0, 9.0, 1.501),
    (0.0, 0.0, None),  # 10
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
