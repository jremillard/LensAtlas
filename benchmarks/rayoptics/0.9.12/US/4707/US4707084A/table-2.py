"""Projection lens for a television tube, 77.83 mm, F/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.01, -5.76e-07, 1.94e-10, -9.6e-14, 1.78e-17),
    4: (0.01, 1.16e-06, 4.57e-10, -1.12e-13, 1.32e-17),
    5: (0.01, 7.09e-08, 1.54e-10, -4.14e-13, 9.03e-17),
    6: (-1.0, 0.0, 0.0, 0.0, 0.0),
    7: (-1.0, -4.79e-06, 1.02e-10, -7.37e-10, -5.17e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (698.318, 5.978, 1.491),  # 1
    (823.548, 34.213, None),
    (51.553, 25.758, 1.491),
    (-512.74, 13.04, None),
    (311.806, 13.61, 1.491),  # 5
    (-98.754, 33.576, None),
    (-31.518, 2.0, 1.491),
    (0.0, 6.949559, None),  # 8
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
