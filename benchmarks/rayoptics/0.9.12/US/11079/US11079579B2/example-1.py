"""Projection system with three curved mirrors, 8 lenses, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-0.9533, 5.644e-08, 3.912e-12, 1.879e-16, -3.003e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (107.15, 6.9, 1.606),  # 1
    (-110.73, 21.91, None),
    (25.28, 7.06, 1.487),
    (-26.03, 1.62, 1.883),
    (44.93, 5.55, None),  # 5
    (0.0, 5.17, None),
    (3895.3, 4.45, 1.658),
    (-29.83, 1.94, None),
    (80.18, 2.0, 1.729),
    (29.05, 8.0, 1.595),  # 10
    (-50.21, 6.0, None),
    (-31.53, 2.54, 1.806),
    (-119.24, 14.7, None),
    (-33.57, 6.76, 1.613),
    (-29.24, 172.8, None),  # 15
    (-107.3, -146.53, "mirror"),
    (306.07, 117.03, "mirror"),
    (395.56, -432.4, "mirror"),  # 18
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
