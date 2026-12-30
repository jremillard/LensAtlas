"""Projection lens, 10 elements, 60.485 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-68.8094, -6.05128e-07, 3.42775e-10, -2.2347e-14, -2.41516e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (106.598, 3.0, 1.59143),  # 1
    (59.404, 10.0, None),
    (139.842, 10.5, 1.62408),
    (-313.535, 0.2, None),
    (96.488, 3.0, 1.66152),  # 5
    (38.226, 43.08, None),
    (-200.746, 2.0, 1.6966),
    (25.909, 7.0, 1.62408),
    (3333.867, 63.58, None),
    (-159.942, 2.0, 1.79192),  # 10
    (176.784, 8.5, 1.51825),
    (-80.919, 0.3, None),
    (-408.57, 6.7, 1.51825),
    (-96.022, 0.2, None),
    (271.191, 8.5, 1.51825),  # 15
    (-99.308, 165.0, None),
    (0.0, 8.0, 1.49383),
    (-106.476, 8.454986, None),  # 18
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
