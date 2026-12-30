"""Telephoto lens, 5 elements, 28.2 mm, f/4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.0001977, 4.23e-06, 0.0, 0.0),
    3: (0.0, 0.0002213, -2.304e-06, 0.0, 0.0),
    4: (0.0, -0.00157, -1.751e-05, 1.241e-06, 0.0),
    5: (0.0, -0.0009404, -1.275e-05, 1.475e-06, 0.0),
    6: (0.0, 0.0004302, -3.136e-05, 0.0, 0.0),
    7: (0.0, 0.0008809, -1.951e-05, 0.0, 0.0),
    8: (0.0, -0.0001094, -4.476e-05, 7.647e-07, 9.472e-08),
    9: (0.0, -0.002198, 0.000479, -3.889e-05, 1.121e-06),
    10: (0.0, -0.002414, 0.000632, -3.91e-05, -5.745e-08),
    11: (0.0, 0.0003584, -5.577e-05, 4.458e-05, -7.033e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.485, None),  # 1
    (11.36, 3.0, 1.544),
    (-17.655, 1.453, None),
    (-50.473, 1.66, 1.65),
    (16.752, 1.8, None),  # 5
    (25.575, 2.824, 1.535),
    (-6.783, 0.15, None),
    (-12.136, 1.335, 1.65),
    (-7.813, 0.03, None),
    (-14.778, 0.822, 1.535),  # 10
    (4.414, 10.51, None),
    (0.0, 0.3, 1.517),
    (0.0, 2.0, None),  # 13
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
