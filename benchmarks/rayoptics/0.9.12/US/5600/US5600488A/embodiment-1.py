"""Projection lens, 7 elements, 35 mm, f/4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.02, -4.4464e-06, 3.8486e-09, -1.5493e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.361, 3.2, 1.71299),  # 1
    (-23.876, 1.1, 1.8061),
    (20.005, 0.64, None),
    (44.935, 1.16, 1.60342),
    (-104.45, 0.5, None),  # 5
    (0.0, 5.74, None),
    (-243.066, 6.88, 1.48749),
    (-14.574, 4.76, None),
    (-13.411, 1.62, 1.80518),
    (-30.507, 5.48, 1.51633),  # 10
    (-25.342, 10.61, None),
    (0.0, 1.97, 1.49176),
    (-17.27, 11.059477, None),  # 13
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
