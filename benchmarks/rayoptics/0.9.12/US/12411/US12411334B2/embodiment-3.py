"""Headset eyepiece, 3 elements, 19.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.99  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-11.894, 6.6598e-05, -7.5449e-07, 4.3204e-09, -2.0618e-11, -1.059e-13, 1.0188e-15, 2.0165e-19, 7.1422e-22, -2.0311e-22),
    3: (90.0, -5.093e-05, -1.6412e-07, -5.4893e-10, -2.611e-12, -8.4544e-15, 7.4121e-18, 7.1377e-19, 6.5305e-23, -5.0571e-23),
    9: (0.0, 5.2297e-06, 1.7442e-08, -8.2624e-12, 2.7055e-13, -1.0573e-15, 9.4549e-19, -1.2703e-20, 0.0, 0.0),
    17: (0.0, 5.2297e-06, 1.7442e-08, -8.2624e-12, 2.7055e-13, -1.0573e-15, 9.4549e-19, -1.2703e-20, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.0, None),  # 1
    (24.533, 5.875, 1.544),
    (126.787, 4.805, None),
    (0.0, 0.1, 1.533),
    (0.0, 0.1, 1.533),  # 5
    (0.0, 0.1, 1.533),
    (0.0, 4.413, 1.544),
    (-36.214, 1.891, 1.645),
    (-72.358, -1.891, "mirror"),
    (-36.214, -4.413, 1.544),  # 10
    (0.0, -0.1, 1.533),
    (0.0, -0.1, 1.533),
    (0.0, 0.1, "mirror"),
    (0.0, 0.1, 1.533),
    (0.0, 4.413, 1.544),  # 15
    (-36.214, 1.891, 1.645),
    (-72.358, 6.516, None),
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
