"""Projection system with three curved mirrors, 8 lenses, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.94  # no value depends on it

ASPHERES = {  # surface: K, A4
    16: (-1.007, 3.622e-08),
    18: (-21.17, 9.184e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (377.81, 6.0, 1.762),  # 1
    (-90.56, 23.82, None),
    (36.5, 6.0, 1.497),
    (-27.76, 2.25, 1.834),
    (63.19, 8.64, None),  # 5
    (0.0, 5.0, None),
    (149.81, 2.9, 1.593),
    (-34.36, 3.55, None),
    (50.89, 3.0, 1.834),
    (27.21, 6.01, 1.497),  # 10
    (-89.56, 7.32, None),
    (-34.32, 2.0, 1.728),
    (-55.55, 17.43, None),
    (-25.36, 2.96, 1.728),
    (-25.4, 139.97, None),  # 15
    (-92.71, -102.08, "mirror"),
    (473.05, 72.26, "mirror"),
    (378.03, -350.7, "mirror"),  # 18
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
