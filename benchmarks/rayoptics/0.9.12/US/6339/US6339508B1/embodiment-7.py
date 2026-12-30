"""Camera lens, 6 elements, 4.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.0002494, 6.4183e-06, 1.9672e-07, 0.0),
    12: (0.0, 0.0015616, -3.6288e-05, 3.4761e-06, -2.0162e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.829, 0.8, 1.48749),  # 1
    (5.794, 1.46, None),
    (44.935, 0.8, 1.48749),
    (7.189, 9.7, None),
    (0.0, 1.0, None),  # 5
    (369.947, 1.71, 1.6935),
    (-8.716, 2.12, None),
    (5.117, 3.35, 1.61272),
    (-21.161, 0.78, 1.80518),
    (3.964, 1.49, None),  # 10
    (14.527, 3.06, 1.58913),
    (-5.306, 0.5, None),
    (0.0, 0.8, 1.51633),
    (0.0, 1.61, 1.54771),
    (0.0, 0.8, None),  # 15
    (0.0, 0.75, 1.51633),
    (0.0, 1.19, None),  # 17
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
