"""US6038068A, example 2: lens for the prime focus of an 8.2 m telescope. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.00835, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 2.2973e-09, 8.2569e-15, -2.0542e-19, 1.1832e-23),
    9: (0.0, 3.0425e-09, 6.5526e-15, -9.2017e-20, 9.3266e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-30000.0, -14139.51204, "mirror"),  # 1
    (-374.63855, -56.0, 1.51633),
    (-371.45054, -444.06776, None),
    (-4250.21858, -16.0, 1.51633),
    (-241.35951, -104.103, None),  # 5
    (0.0, -15.0, 1.589206),
    (-900.0, -30.0, 1.589129),
    (0.0, -10.0, None),
    (-313.20291, -46.0, 1.569069),
    (1160.8609, -165.0, None),  # 10
    (0.0, -15.0, 1.51633),
    (0.0, -0.9597322, None),  # 12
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
