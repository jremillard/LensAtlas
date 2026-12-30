"""Projection lens, 10 elements, 56.373 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-32.7461, 2.79797e-07, 2.5654e-10, -2.10937e-13, 1.18654e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (146.193, 3.0, 1.66152),  # 1
    (65.152, 10.0, None),
    (81.108, 13.0, 1.60718),
    (-552.48, 0.2, None),
    (122.178, 3.0, 1.66152),  # 5
    (41.551, 43.84, None),
    (-115.478, 2.0, 1.71615),
    (24.454, 7.0, 1.62408),
    (-1112.38, 65.32, None),
    (-157.855, 2.0, 1.79192),  # 10
    (204.273, 8.5, 1.51825),
    (-74.53, 0.3, None),
    (-421.41, 6.7, 1.51825),
    (-103.49, 0.2, None),
    (230.114, 8.5, 1.51825),  # 15
    (-103.822, 165.0, None),
    (0.0, 8.0, 1.49383),
    (-96.864, 8.333372, None),  # 18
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
