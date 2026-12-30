"""Endoscope objective, 4 elements, 0.79 mm, f/5.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.04  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.03433099, 0.47600102, -0.95719219, 2.0261452),
    10: (0.0, 0.094958424, 0.19887186, -5.6841522, 16.851212),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.45, 1.883),  # 1
    (0.9128, 0.32, None),
    (0.0, 0.86, 1.89286),
    (0.0, 0.3, None),
    (0.0, 1.15, 1.89286),  # 5
    (0.0, 0.0, None),
    (0.0, 0.035, None),
    (0.0, 0.6, 1.69895),
    (-1.7856, 0.3, None),
    (2.2913, 0.85, 1.497),  # 10
    (-0.8333, 0.37, 1.92286),
    (-1.4005, 0.5285, None),
    (0.0, 1.05, 1.5592),
    (0.0, 1.15, 1.5592),
    (0.0, 0.15, 1.51633),  # 15
    (0.0, 0.0484, None),  # 16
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
