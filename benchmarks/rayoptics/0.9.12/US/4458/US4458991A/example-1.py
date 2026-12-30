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
    10: (0.0, -0.0082567, -2.7542e-05, 1.0247e-06, 1.6905e-06, -2.0236e-07, -5.8172e-09, 1.4768e-09, -6.0362e-11, 7.2505e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.38, 6.33, 1.6516),  # 1
    (48.21, 0.29, None),
    (29.12, 6.06, 1.56384),
    (83.04, 2.52, None),
    (-221.77, 1.9, 1.84666),  # 5
    (44.21, 3.85, None),
    (48.12, 1.45, 1.816),
    (20.07, 8.21, 1.62096),
    (-72.49, 24.04, None),
    (-17.68, 4.17, 1.49171),  # 10
    (-25.82, 28.19719, None),  # 11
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
