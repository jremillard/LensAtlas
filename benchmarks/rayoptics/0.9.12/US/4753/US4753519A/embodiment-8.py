"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 854.2369  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.579979, -2.3724e-07, 5.47455e-11, -2.59253e-14, 1.58578e-18),
    2: (0.0, -5.00883e-08, 5.4434e-11, -2.08555e-14, 1.56249e-18),
    5: (-3.97953, -5.31545e-06, 2.11712e-09, -7.50059e-13, 1.37462e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (91.025, 19.01, 1.494),  # 1
    (-765.802, 62.62, None),
    (161.096, 13.83, 1.662),
    (-197.805, 50.37, None),
    (-44.078, 5.19, 1.494),  # 5
    (-86.427, 3.02, 1.4),
    (0.0, 9.77, 1.507),
    (-2031.043, 0.0, None),  # 8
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
