"""Camera lens, 6 elements, 10 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.43185, -0.00011914, 2.0002e-05, -2.1183e-06, 7.5014e-08),
    11: (-225.62, 0.00029035, -6.129e-07, 1.8758e-09, -3.0797e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.284, 1.27, 1.58313),  # 1
    (4.684, 0.78, None),
    (7.251, 2.28, 1.883),
    (51.396, 2.27, None),
    (0.0, 2.22, None),  # 5
    (0.0, 0.68, None),
    (-4.991, 0.7, 1.92286),
    (-14.303, 3.08, 1.7725),
    (-5.84, 0.13, None),
    (11.084, 2.65, 1.6935),  # 10
    (-138.751, 2.53, None),
    (0.0, 2.8, 1.51633),
    (0.0, 5.881989, None),  # 13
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
