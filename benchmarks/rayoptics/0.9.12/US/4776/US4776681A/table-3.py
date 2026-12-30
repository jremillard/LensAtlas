"""Projection lens for a television tube, 68.2 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.278e-06, -2.437e-09, -3.189e-13, 4.675e-16, 4.145e-19, -2.057e-22),
    2: (0.0, -1.06e-06, -2.003e-09, -1.9e-13, 6.56e-16, 3.323e-19, -1.829e-22),
    5: (0.0, 8.704e-07, -3.163e-09, 6.699e-13, 6.784e-16, 3.451e-19, -3.479e-22),
    6: (0.0, 2.129e-06, -1.18e-09, -1.835e-12, 1.491e-15, 9.406e-19, -6.336e-22),
    10: (0.0, -1.233e-06, 5.939e-10, -9.726e-14, 4.616e-18, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (66.258, 7.0, 1.492),  # 1
    (87.397, 17.309, None),
    (81.03, 17.75, 1.589),
    (-93.225, 25.336, None),
    (-333.243, 8.0, 1.492),  # 5
    (-89.717, 21.559, None),
    (-38.754, 3.0, 1.492),
    (-42.0, 1.94, 1.439),
    (0.0, 12.7, 1.54),
    (-500.0, 0.0, None),  # 10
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
