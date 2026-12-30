"""Projection television lens corrected for color, with 5 lenses, f = 102.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.33, 1.16e-07, -1.99e-11, 4.75e-15, -3.98e-19),
    4: (-0.01, 3.74e-07, 7.74e-11, -1.94e-14, 2.38e-18),
    7: (0.01, -1.21e-07, -2.74e-11, -4.28e-15, -1.17e-18),
    9: (0.01, -4.07e-06, 2.43e-09, -6.53e-13, 8.65e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 9.104, 1.491),  # 1
    (-433.416, 122.0, None),
    (67.75, 24.273, 1.491),
    (-1354.407, 2.686, None),
    (-5885.635, 7.0, 1.589),  # 5
    (147.912, 0.411, None),
    (97.363, 18.0, 1.491),
    (-168.433, 55.271, None),
    (-48.009, 2.0, 1.491),
    (0.0, 2.053502, None),  # 10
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
