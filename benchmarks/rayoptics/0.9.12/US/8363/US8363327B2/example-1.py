"""Projection lens, 4 elements, 9.356 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.47  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.072164, 0.0068281, -0.00041056, 5.7267e-05, -3.1095e-06, 1.2275e-07),
    2: (0.921134, 0.00053368, 0.00011657, -1.4307e-06, -1.8543e-07, 1.9921e-08),
    4: (-0.36246, -0.0026431, 0.00012309, -4.7108e-06, -3.5078e-07, 3.6732e-08),
    5: (-46.0948, -0.0029246, 0.00017328, 1.3165e-05, -2.9203e-06, 1.7089e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.898908, 3.278817, 1.830506),  # 1
    (-7.000298, 0.1, None),
    (0.0, 0.1, None),
    (4.263075, 3.064674, 1.743267),
    (-13.06377, 0.19138, None),  # 5
    (-109.5523, 1.119564, 1.784603),
    (4.023385, 6.941096, None),
    (7.621422, 3.1885, 1.751427),
    (28.76166, 0.38813, None),
    (0.0, 0.4, 1.508469),  # 10
    (0.0, 0.306, None),  # 11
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
