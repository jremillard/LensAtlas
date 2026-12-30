"""Ultra-short projection system with three mirrors, 125x, 80 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.071  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.1061689, 2.073994e-06, -4.391544e-10, 1.949004e-13, -4.812829e-17, 7.116146e-21),
    28: (-4.787871, -2.904389e-08, 1.909389e-12, -8.308591e-17, 2.11295e-21, -2.328039e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 25.75, 1.51633),  # 1
    (0.0, 3.648092, None),
    (-250.28858, 6.0, 1.986125),
    (-49.21333, 0.1, None),
    (33.51972, 8.0, 1.92701),  # 5
    (86.85688, 9.357735, None),
    (434.14453, 2.126957, 1.986125),
    (22.97156, 11.390743, 1.459223),
    (-38.15519, 27.98778, None),
    (39.0007, 7.0, 1.673378),  # 10
    (-113.64727, 15.328936, None),
    (-54.49192, 4.37279, 1.930507),
    (58.30287, 4.0, None),
    (79.10658, 7.0, 1.843691),
    (-52.92728, 4.530482, None),  # 15
    (-27.26682, 7.589622, 1.986125),
    (-39.01552, 64.695899, None),
    (-118.25109, 8.0, 1.9037),
    (-94.77445, 37.635425, None),
    (-442.3688, 19.0, 1.804198),  # 20
    (-188.49008, 30.169182, None),
    (-65.57949, -30.169182, "mirror"),
    (-188.49008, -19.0, 1.804198),
    (-442.3688, -35.635425, None),
    (0.0, 35.635425, "mirror"),  # 25
    (-442.3688, 19.0, 1.804198),
    (-188.49008, 51.551139, None),
    (52.78429, -155.0, "mirror"),  # 28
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
out["fM1"] = None  # this program cannot calculate it
out["fM3"] = None  # this program cannot calculate it
print(json.dumps(out))
