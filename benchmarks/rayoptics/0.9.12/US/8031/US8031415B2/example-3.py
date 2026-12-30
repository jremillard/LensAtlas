"""Miniature camera lens, 3 elements, 1.552 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.077  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.14, 0.474, -0.752, 3.57, -6.42),
    5: (38.1, 0.233, 0.149, -4.41, 14.8),
    6: (587.0, -0.21, -1.25, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.237, None),  # 1
    (0.931, 0.191, 1.515),
    (0.0, 0.621, 1.713),
    (0.0, 0.15, 1.6363),
    (-3.554, 0.1, None),  # 5
    (-13.306, 0.05, 1.6363),
    (0.0, 0.3, 1.5163),
    (0.0, 0.1, None),
    (0.0, 0.2, 1.5163),
    (0.0, 0.49, None),  # 10
    (0.0, -0.002905, None),  # 11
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
