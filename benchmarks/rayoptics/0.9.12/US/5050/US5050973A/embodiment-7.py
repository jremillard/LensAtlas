"""Copying lens, 1:1, 150 mm, F/7, four lenses with aspheres. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -8.7454e-08, 1.7016e-10, 2.7351e-11, -1.6079e-13, 9.3704e-16, -2.2208e-18),
    2: (0.0, -2.1518e-07, -1.2514e-10, 1.1352e-11, -5.6121e-14, -6.7068e-17, 0.0),
    3: (0.0, 2.5249e-07, -7.0953e-10, -8.433e-12, 7.5238e-14, 0.0, 0.0),
    4: (0.0, -8.8133e-08, 5.3568e-10, 1.3181e-11, 1.3875e-13, 7.4276e-16, 0.0),
    6: (0.0, 8.8133e-08, -5.3568e-10, -1.3181e-11, -1.3875e-13, -7.4276e-16, 0.0),
    7: (0.0, -2.5249e-07, 7.0953e-10, 8.4003e-12, -7.5238e-14, 0.0, 0.0),
    8: (0.0, 2.1518e-07, 1.2514e-10, -1.1352e-11, 5.6121e-14, 6.7068e-17, 0.0),
    9: (0.0, 8.7454e-08, -1.7016e-10, -2.7351e-11, 1.6079e-13, -9.3704e-16, 2.2208e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (31.381, 4.22, 1.6935),  # 1
    (60.36, 0.15, None),
    (31.071, 3.21, 1.7569),
    (21.975, 5.99, None),
    (0.0, 5.99, None),  # 5
    (-21.975, 3.21, 1.7569),
    (-31.071, 0.15, None),
    (-60.36, 4.22, 1.6935),
    (-31.381, 287.245, None),  # 9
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
