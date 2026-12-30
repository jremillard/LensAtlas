"""Headset eyepiece, 3 elements, 19.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.99  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-9.7435, 6.4634e-05, -6.9913e-07, 4.9207e-09, -1.8438e-11, -1.5556e-13, 5.1182e-16, 1.8205e-18, 5.3367e-20, -4.1168e-22),
    3: (90.0, -3.0925e-05, -3.6771e-07, 1.9661e-09, -9.7058e-12, -6.4398e-14, 6.8206e-17, 2.2308e-18, 5.4754e-21, -7.8393e-23),
    9: (0.0, 5.0297e-06, 1.2349e-08, 1.5945e-10, -1.0803e-12, 2.0297e-15, 2.9897e-17, -1.3317e-19, 0.0, 0.0),
    17: (0.0, 5.0297e-06, 1.2349e-08, 1.5945e-10, -1.0803e-12, 2.0297e-15, 2.9897e-17, -1.3317e-19, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.0, None),  # 1
    (24.606, 6.704, 1.544),
    (126.414, 4.096, None),
    (0.0, 0.1, 1.533),
    (0.0, 0.1, 1.533),  # 5
    (0.0, 0.1, 1.533),
    (0.0, 2.0, 1.645),
    (62.105, 4.662, 1.544),
    (-71.153, -4.662, "mirror"),
    (62.105, -2.0, 1.645),  # 10
    (0.0, -0.1, 1.533),
    (0.0, -0.1, 1.533),
    (0.0, 0.1, "mirror"),
    (0.0, 0.1, 1.533),
    (0.0, 2.0, 1.645),  # 15
    (62.105, 4.662, 1.544),
    (-71.153, 6.038, None),
    (0.0, 0.1, 1.533),
    (0.0, 0.1, 1.533),  # 19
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
