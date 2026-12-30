"""Projection lens for a television tube, 84.3 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.012e-07, -2.904e-11, -4.217e-13, -1.305e-16, 1.782e-20, 2.575e-23),
    2: (0.0, 2.45e-07, 3.88e-10, -6.627e-13, -9.977e-17, 8.908e-20, 1.446e-23),
    5: (0.01, 5.275e-07, 1.558e-09, -6.502e-14, -2.145e-16, -1.005e-19, 3.51e-23),
    6: (0.0, 1.726e-06, 1.716e-09, 1.073e-13, -8.155e-17, -6.784e-20, 8.617e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (59.231, 9.0, 1.492),  # 1
    (82.012, 22.198, None),
    (69.47, 25.0, 1.517),
    (-119.732, 13.51, None),
    (-106.983, 8.0, 1.492),  # 5
    (-82.691, 33.514, None),
    (-43.339, 5.0, 1.527),
    (-49.7, 5.0, 1.412),
    (0.0, 12.5, 1.527),
    (-350.0, 0.0, None),  # 10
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
