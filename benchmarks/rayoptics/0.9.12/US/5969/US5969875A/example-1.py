"""Projection lens, 9 elements, 25.02 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.1143, 1.214e-07, 2.197e-09, -6.275e-12, 8.438e-15, -9e-18, 4.502e-21),
    17: (-2.304, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (113.11, 11.9, 1.51633),  # 1
    (-267.29, 0.2, None),
    (41.99, 3.0, 1.49171),
    (23.96, 15.97, None),
    (-45.36, 2.0, 1.6968),  # 5
    (77.27, 15.5, None),
    (719.44, 2.0, 1.6968),
    (35.11, 10.63, None),
    (60.86, 6.7, 1.84666),
    (-1926.28, 41.0, None),  # 10
    (-1394.67, 2.6, 1.84666),
    (49.85, 15.5, 1.62299),
    (-55.38, 0.2, None),
    (64.7, 7.0, 1.60311),
    (-708.4, 25.0, None),  # 15
    (0.0, 59.0, None),
    (32.36, 6.5, 1.51633),
    (0.0, 6.080618, None),  # 18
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
