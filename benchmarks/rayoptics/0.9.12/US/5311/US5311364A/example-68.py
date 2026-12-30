"""Reproduction lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.148534, 5.4488e-07, -4.46336e-09, -3.08116e-11, 4.6951e-13),
    8: (2.192532, -4.6166e-07, 3.37438e-09, 1.00874e-11, 2.93553e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.15, 7.072, 1.816),  # 1
    (115.568, 2.212, 1.84001),
    (35.289, 0.364, None),
    (13.519, 2.319, 1.847),
    (9.961, 10.091, None),  # 5
    (-8.904, 1.92, 1.847),
    (-11.439, 0.324, None),
    (-87.428, 2.198, 1.83128),
    (123.148, 5.524, 1.81963),
    (-20.584, 28.715, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 0.0, None),  # 12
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
