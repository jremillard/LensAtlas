"""Copier lens that the light passes twice, 189 mm, F/5, with a mirror at the back. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -2.646862e-06, -7.556268e-10, 4.878519e-13, 4.075874e-17, -7.304585e-21),
    6: (0.0, -2.679504e-06, -6.145071e-10, 6.152593e-13, 4.487892e-17, -1.148999e-20),
    10: (0.0, -2.679504e-06, -6.145071e-10, 6.152593e-13, 4.487892e-17, -1.148999e-20),
    11: (0.0, -2.646862e-06, -7.556268e-10, 4.878519e-13, 4.075874e-17, -7.304585e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 5.969, 1.522),  # 1
    (0.0, 0.254, None),
    (339.3694, 7.8486, 1.755),
    (204.9399, 0.5842, None),
    (104.149144, 8.2296, 1.49),  # 5
    (101.964236, 21.7424, None),
    (238.887, 4.2164, 1.589),
    (-994.791, -4.2164, "mirror"),
    (238.887, -21.7424, None),
    (101.964236, -8.2296, 1.49),  # 10
    (104.149144, -0.5842, None),
    (204.9399, -7.8486, 1.755),
    (339.3694, -0.254, None),
    (0.0, -5.969, 1.522),
    (0.0, -343.7763, None),  # 15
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
