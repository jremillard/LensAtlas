"""Camera lens, 7 elements, 18.32 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    2: (2.13028, 9.86836e-05, 4.88682e-08, -9.74939e-08, 0.0, 0.0, 0.0, -1.1186e-10),
    13: (-2.63168, 0.000186803, 0.0, 3.76968e-06, 0.0, 1.35267e-07, 0.0, -1.07927e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (50.0, 0.8, 1.48749),  # 1
    (12.233, 2.72, None),
    (-24.379, 0.8, 1.62588),
    (77.306, 0.2, None),
    (16.097, 0.8, 1.80518),  # 5
    (9.256, 2.39, 1.883),
    (-37.72, 1.51, None),
    (0.0, 1.0, None),
    (14.655, 2.44, 1.883),
    (-9.325, 0.8, 1.68893),  # 10
    (12.454, 1.59, None),
    (-13.674, 1.2, 1.8208),
    (-15.035, 13.084, None),
    (0.0, 1.4, 1.5168),
    (0.0, 0.500388, None),  # 15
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
