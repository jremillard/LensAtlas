"""Dot projector lens, 3 lenses, 4.2 mm, NA 0.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.302, -0.191, 2.41, -13.5, 37.3, -40.6),
    2: (7.476, -0.623, 2.85, -24.6, 86.8, -146.0),
    3: (0.528, -7.85, 25.2, -113.0, 559.0, 0.0),
    4: (-43.158, -2.34, 13.3, -21.4, 9.26, 3.93),
    5: (-82.66, 0.00477, -0.182, 0.335, -0.223, 0.0486),
    6: (-0.229, 0.0402, -0.0461, 0.0222, 0.0399, -0.0148),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.7, 0.482, 1.616),  # 1
    (1.676, 0.66, None),
    (-0.619, 0.17, 1.507),
    (1.06, 0.833, None),
    (9.235, 0.563, 1.616),  # 5
    (-1.13, 0.4, None),
    (0.0, 300.0, None),  # 7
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
