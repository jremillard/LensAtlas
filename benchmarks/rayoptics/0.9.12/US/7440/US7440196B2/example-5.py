"""Camera lens, 6 elements, 8.288 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.41  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (1.928, -0.00293456, 7.98693e-05, -1.41098e-05, 1.02597e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (98.943, 0.55, 1.51633),  # 1
    (6.459, 1.63, None),
    (11.609, 1.43, 2.0033),
    (-35.108, 0.6, None),
    (0.0, 0.4, None),  # 5
    (4.858, 1.95, 1.816),
    (-3.964, 0.01, 1.56384),
    (-3.964, 0.5, 1.80518),
    (3.378, 2.43, None),
    (-36.446, 4.01, 1.8061),  # 10
    (-5.253, 3.03, None),
    (0.0, 1.0, 1.51633),
    (0.0, 0.49, None),  # 13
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
