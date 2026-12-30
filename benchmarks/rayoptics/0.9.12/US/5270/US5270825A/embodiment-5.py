"""Telephoto lens, 4 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    6: (0.0, -0.30802, 1.6161),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0263, None),  # 1
    (0.0, 0.0876, 1.51633),
    (0.0, 0.1926, None),
    (0.0, 0.0876, 1.51633),
    (0.0, 0.0963, None),  # 5
    (0.7068, 0.1734, 1.7859),
    (5.8596, 0.0438, None),
    (-1.6385, 0.07, 1.7847),
    (0.7826, 0.0832, None),
    (2.8652, 0.1165, 1.883),  # 10
    (-1.2074, 0.0394, None),
    (-7.6465, 0.0788, 1.70154),
    (-1.2684, 0.2097, None),
    (0.0, 0.0963, 1.52),
    (0.0, 0.0175, None),  # 15
    (0.0, 0.4106, 1.54869),
    (0.0, 0.0175, None),
    (0.0, 0.3152, 1.8061),
    (0.0, 0.035, 1.51633),
    (0.0, 0.022687, None),  # 20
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
