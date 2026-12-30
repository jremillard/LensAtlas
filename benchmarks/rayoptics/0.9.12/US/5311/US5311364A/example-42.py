"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.002573, -1.79411e-07, 9.10678e-10, 1.87968e-12, -2.99375e-14),
    8: (0.715988, -1.51707e-07, 2.3578e-09, 8.16645e-12, -3.74693e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.072, 7.038, 1.816),  # 1
    (113.114, 2.149, 1.8436),
    (34.689, 0.357, None),
    (13.319, 2.312, 1.847),
    (9.882, 10.209, None),  # 5
    (-8.578, 1.877, 1.847),
    (-10.906, 0.38, None),
    (-85.013, 2.148, 1.84153),
    (141.065, 5.515, 1.81673),
    (-20.498, 27.567, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.139449, None),  # 12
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
