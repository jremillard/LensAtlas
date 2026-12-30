"""Projection lens, 5 elements, 127.3 mm, f/1.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-13.5632, -7.51572e-11, -3.1396e-11, 3.85386e-15, -5.6577e-19),
    2: (-0.000716866, -7.77068e-08, -6.65768e-12, -6.77187e-16, -7.56652e-21),
    7: (-1.57644, 4.87928e-07, -2.90144e-11, 6.71503e-14, -6.2303e-18),
    8: (-132.102, 5.025e-07, -3.73564e-11, 1.10709e-13, -1.76059e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (233.83, 11.32, 1.493834),  # 1
    (-9416.98, 84.61, None),
    (94.529, 35.46, 1.518253),
    (-147.706, 0.94, None),
    (-144.721, 4.72, 1.624084),  # 5
    (-662.684, 15.49, None),
    (369.001, 11.32, 1.493834),
    (-356.409, 56.11, None),
    (-55.784, 4.72, 1.518253),
    (0.0, 8.9, 1.4),  # 10
    (0.0, 10.4, 1.54),
    (0.0, -14.34552, None),  # 12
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
