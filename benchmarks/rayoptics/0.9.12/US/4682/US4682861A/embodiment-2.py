"""Projection lens for a television tube, 103.09 mm, F/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -0.0002275, 0.0, -3.371e-07, 0.0, -1.12e-10, 0.0, 2.48e-15, 0.0, -2.861e-18),
    6: (0.0, 0.0, 4.181e-06, 3.755e-07, -2.16e-09, -4.283e-10, -1.589e-12, 2.401e-13, 3.542e-17, -4.216e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (138.291, 10.02, 1.49375),  # 1
    (551.418, 42.75, None),
    (347.059, 29.76, 1.60548),
    (-104.888, 10.21, None),
    (142.523, 22.04, 1.49375),  # 5
    (290.336, 49.17, None),
    (-57.8, 5.0, 1.51825),
    (0.0, 2.0, None),
    (0.0, 6.1, 1.442),
    (0.0, 10.9, 1.54212),  # 10
    (5000.0, 0.0, None),  # 11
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^1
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
