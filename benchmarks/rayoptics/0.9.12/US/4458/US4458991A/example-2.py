"""Telephoto wide-angle lens, 6 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    10: (0.0, -0.0058796, -0.00011655, 1.4912e-05, 6.2093e-07, -2.1016e-07, -2.1913e-09, 1.5212e-09, -6.9879e-11, 7.0012e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.33, 5.64, 1.6516),  # 1
    (46.6, 0.29, None),
    (28.27, 5.82, 1.51633),
    (92.14, 2.29, None),
    (-175.65, 2.2, 1.84666),  # 5
    (41.88, 3.36, None),
    (65.81, 7.96, 1.63636),
    (-29.57, 1.45, 1.816),
    (-53.41, 22.93, None),
    (-16.58, 4.19, 1.49171),  # 10
    (-24.02, 34.37782, None),  # 11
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
                coefs=[0.0, *terms],  # starts with r^1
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
