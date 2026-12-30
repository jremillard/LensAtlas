"""Projection lens, 11 elements, 16.69 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 3.325e-06, -1.072e-07, 9.28e-10, -4.416e-12, 7.875e-15),
    4: (-4.329, 1.074e-05, -1.779e-07, 1.11e-09, -4.812e-12, 8.364e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.29, 1.6, 1.744),  # 1
    (17.02, 9.91, None),
    (-72.76, 2.5, 1.58313),
    (24.34, 17.1, None),
    (-51925.77, 5.32, 1.62588),  # 5
    (-47.06, 31.58, None),
    (46.69, 3.55, 1.66998),
    (213.8, 29.25, None),
    (32.05, 2.45, 1.48749),
    (82.78, 7.0, None),  # 10
    (0.0, 3.99, None),
    (4790.18, 1.0, 1.834),
    (18.45, 5.06, 1.48749),
    (-33.27, 2.71, None),
    (-17.98, 1.1, 1.834),  # 15
    (45.1, 5.19, 1.48749),
    (-26.39, 0.44, None),
    (103.08, 7.55, 1.48749),
    (-22.83, 5.96, None),
    (175.98, 2.75, 1.80518),  # 20
    (-98.28, 2.0, None),
    (0.0, 27.24, 1.51633),
    (0.0, 18.0, 1.80518),
    (0.0, 12.87095, None),  # 24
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
