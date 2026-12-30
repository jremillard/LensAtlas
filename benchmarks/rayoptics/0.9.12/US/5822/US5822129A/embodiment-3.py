"""Projection lens, 6 elements, 22.93 mm, f/3.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.7248e-06, -9.84819e-10, 6.85046e-13),
    2: (0.0, -2.21633e-06, -7.99371e-11, 6.54207e-13),
    5: (0.0, 1.3492e-05, -6.87413e-08, 2.29989e-10),
    6: (0.0, 2.23589e-05, 2.07873e-09, 7.51985e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (120.0, 7.0, 1.49108),  # 1
    (95.0, 3.0, None),
    (128.0936, 2.0, 1.4645),
    (25.0438, 61.0, None),
    (-30.0, 5.0, 1.49108),  # 5
    (-35.0, 6.0, None),
    (2958.7019, 17.0, 1.6968),
    (-31.7573, 10.0, None),
    (48.9228, 1.5, 1.860741),
    (21.5651, 18.0, 1.6968),  # 10
    (82.2723, 32.2606, None),  # 11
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
