"""Projection lens for a television tube, 102.3 mm, F/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.326, 8.17e-08, 2.51e-12, 4.66e-16, 3.12e-21),
    4: (0.01, 3.31e-07, 5.71e-11, -4.96e-15, 3.2e-18),
    8: (0.01, 6.07e-07, 6.32e-10, -5.41e-13, 2.7e-16),
    9: (0.01, -1.28e-06, -9.12e-11, 9.06e-13, -6.9e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (219.098, 9.104, 1.491),  # 1
    (373.597, 122.0, None),
    (67.227, 16.052, 1.491),
    (178.945, 5.068, None),
    (93.902, 19.654, 1.516),  # 5
    (-339.234, 28.029, None),
    (0.0, 5.0, 1.491),
    (819.971, 27.411, None),
    (-49.111, 2.0, 1.491),
    (0.0, 3.140472, None),  # 10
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
