"""Projection lens for a pocket projector, 7.67 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.712, -0.000909, 5.94e-06, -3.09e-08, -4.78e-11, 2.43e-13),
    2: (-1.56, 0.00127, -3.04e-05, 6.46e-07, -5.25e-09, -1.87e-11),
    3: (0.0, 0.000452, 9.81e-07, 6.64e-09, 5.36e-10, 0.0),
    4: (0.0, 0.000186, 1.85e-07, -1.97e-09, 1.95e-10, 0.0),
    11: (0.0, -0.000366, -6.92e-07, 1.29e-07, 8.91e-10, 0.0),
    12: (0.0, -2.99e-05, 1.01e-06, 1.71e-08, 4.93e-10, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.12, 2.17, 1.525),  # 1
    (3.23, 8.62, None),
    (-8.2, 5.49, 1.525),
    (-13.13, 0.1, None),
    (10.88, 3.46, 1.8),  # 5
    (51.75, 5.82, None),
    (0.0, 2.31, None),
    (-11.85, 4.19, 1.497),
    (-4.9, 1.2, 1.921),
    (-7.82, 0.1, None),  # 10
    (-16.12, 4.61, 1.525),
    (-12.03, 0.1, None),
    (30.8, 5.43, 1.497),
    (-13.36, 9.665, None),  # 14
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
out["TT"] = None  # this program cannot calculate it
print(json.dumps(out))
