"""Projection television lens corrected for color, with 5 lenses, f = 102.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.33, 1.14e-07, -1.96e-11, 4.67e-15, -3.89e-19),
    4: (-0.01, 3.68e-07, 7.36e-11, -1.95e-14, 2.51e-18),
    7: (0.01, -1.32e-07, -2.86e-11, -4.22e-15, -9.02e-19),
    9: (0.01, -4.16e-06, 2.49e-09, -6.84e-13, 8.21e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 9.104, 1.491),  # 1
    (-451.3, 122.0, None),
    (68.335, 23.923, 1.491),
    (-971.62, 2.115, None),
    (-3992.24, 7.0, 1.589),  # 5
    (139.816, 0.411, None),
    (95.792, 20.0, 1.491),
    (-163.414, 55.594, None),
    (-48.628, 2.0, 1.491),
    (0.0, 2.053275, None),  # 10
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
