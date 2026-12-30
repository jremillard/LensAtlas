"""Projection lens for a television tube, 73.24 mm, F/1.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.14e-07, 1.54e-10, -1.18e-13, 2.64e-17),
    4: (0.01, 1e-06, 9.29e-10, -5.53e-13, 2.55e-16),
    5: (0.01, -2.75e-07, -1.46e-10, -8.14e-14, 6.55e-17),
    8: (0.01, -2.57e-06, 7.85e-09, -1.49e-11, 1.12e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (115.05, 8.949, 1.491),  # 1
    (183.743, 31.946, None),
    (45.82, 21.028, 1.491),
    (-525.725, 13.865, None),
    (441.896, 10.922, 1.491),  # 5
    (-81.69, 22.318, None),
    (-30.78, 2.0, 1.491),
    (0.0, 8.935696, None),  # 8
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
