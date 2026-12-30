"""Rear projection lens with a prism that folds the light, 13.10 mm F/2.8, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.66  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (14.0327, 4.61e-06, -1.42e-09, 2.72e-14, 1.75e-16, -4.9e-20),
    2: (-4.89066, 7.1e-06, 1.47e-09, -4.29e-12, -1.12e-13, 0.0),
    12: (3.29686, 6.22e-06, -2.02e-08, -1.02e-10, -1.12e-13, 0.0),
    13: (4.05452, 1.82e-05, 1.19e-08, -1.39e-10, 2.43e-13, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (252.90973, 5.0, 1.4914),  # 1
    (46.74273, 9.1964, None),
    (67.97958, 3.0, 1.713),
    (34.16187, 12.2918, None),
    (124.40039, 2.46, 1.618),  # 5
    (31.48367, 13.3662, None),
    (0.0, 55.0, 1.5168),
    (0.0, 2.0, None),
    (85.90401, 11.0809, 1.80518),
    (-364.95958, 6.1995, None),  # 10
    (0.0, 22.0344, None),
    (-65.69581, 4.2909, 1.4914),
    (-68.0137, 0.5298, None),
    (101.03827, 14.0716, 1.4931),
    (-25.5165, 0.2, None),  # 15
    (-41.5863, 2.5, 1.8061),
    (40.11972, 0.0301, 1.514),
    (40.11972, 12.855, 1.62041),
    (-57.10394, 0.5, None),
    (124.8293, 7.056, 1.58913),  # 20
    (-73.93155, 11.6, None),
    (0.0, 0.3, 1.5168),
    (0.0, 30.0, 1.60942),
    (0.0, 2.6, 1.5168),
    (0.0, 7.458374, None),  # 25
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
