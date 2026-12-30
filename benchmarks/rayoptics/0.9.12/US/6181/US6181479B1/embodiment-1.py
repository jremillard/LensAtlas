"""Eyepiece, 6 elements, 25.02 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -3.450584e-05, -1.803346e-08, -8.317521e-11, 4.066094e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 25.0, None),  # 1
    (21.5757, 6.4, 1.713),
    (63.505, 0.74, None),
    (30.731, 3.0, 1.49023),
    (53.9341, 2.36, None),  # 5
    (157.6196, 1.8, 1.84666),
    (23.3182, 1.44, None),
    (33.4705, 7.1, 1.713),
    (-34.03, 0.3, None),
    (72.0373, 4.3, 1.713),  # 10
    (-69.2233, 1.5, 1.84666),
    (-2338.7947, 10.7, None),
    (-40.0, 0.020357, None),  # 13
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
