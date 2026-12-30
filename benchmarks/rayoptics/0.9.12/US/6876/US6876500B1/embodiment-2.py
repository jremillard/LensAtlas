"""Telephoto lens, 2 elements, 6.79 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-3.6664, 0.0, 0.18095, 0.0, -0.045645, 0.0, -0.00082493, 0.0, 0.0048394),
    2: (-0.929975, 0.0, 0.063126, 0.0, 0.15779, 0.0, -0.040507, 0.0, 0.017088),
    3: (-0.49354, -0.050729, 0.054714, -0.15489, 0.047304, 0.062181, 0.00061038, -0.021476, -0.0041619),
    4: (-13.392, -0.066929, 0.14304, -0.1831, 0.048379, 0.046011, -0.018285, -0.010159, 0.0029977),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3457, 1.2, 1.49023),  # 1
    (1.5589, 0.6, None),
    (4.5101, 0.7, 1.49023),
    (4.116, 3.35, None),
    (0.0, 0.3, 1.5168),  # 5
    (0.0, 0.001712, None),  # 6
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
