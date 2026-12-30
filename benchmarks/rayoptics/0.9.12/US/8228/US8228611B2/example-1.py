"""Projection lens, 5 elements, 9.929 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0010078, 7.9502e-05, -1.5496e-05, 1.6867e-06, -5.4521e-08),
    4: (0.0, 0.0026085, -3.7372e-05, 9.541e-06, -6.1046e-07, 3.1154e-08),
    8: (0.0, -0.00081796, -0.00044981, 9.3352e-05, -1.018e-05, 4.4544e-07),
    9: (0.0, -0.0059068, -0.00052819, 0.0001266, -1.8805e-05, 7.6003e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.13926, 0.8, 1.666816),  # 1
    (-10.5939, 0.548844, None),
    (-4.75711, 3.19823, 1.67679),
    (-4.23989, 1.0, None),
    (0.0, 0.1, None),  # 5
    (5.393974, 2.502047, 1.617965),
    (-18.559, 0.1, None),
    (16.98693, 0.8, 1.68916),
    (3.146381, 7.379251, None),
    (7.498392, 3.045746, 1.514562),  # 10
    (95.87982, 0.390549, None),
    (0.0, 0.4, 1.508469),
    (0.0, 0.306, None),  # 13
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
