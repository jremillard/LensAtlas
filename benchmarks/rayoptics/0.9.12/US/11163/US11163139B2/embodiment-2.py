"""Miniature camera lens, 6 elements, 3.351 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-13.9, 0.511, -1.36, 2.65, -2.61, -0.684, 5.68, -8.58, 7.12, -2.72),
    2: (-5.72, -0.232, 0.0949, 0.0955, 0.588, -1.48, -0.622, 0.731, 0.602, -0.127),
    3: (-52.9, -0.328, 0.388, 0.684, -1.61, -3.53, 20.7, -38.0, 30.1, -9.14),
    4: (-220.0, -0.278, 0.19, 1.37, -3.64, -5.64, 53.1, -117.0, 112.0, -41.7),
    5: (-235.0, -0.535, 0.0928, 2.58, -11.9, 24.4, -14.1, -32.5, 59.6, -28.5),
    6: (6.62, -0.131, -0.233, 0.509, -0.792, 0.462, 0.253, -0.493, 0.208, -0.00962),
    7: (-402.0, 0.0618, -0.0638, 0.0376, 0.0172, -0.0259, -0.0253, 0.00986, 0.0124, -0.00497),
    8: (-15.6, -0.308, 0.621, -0.93, 1.0, -0.512, -0.00953, 0.122, -0.0478, 0.006),
    9: (189.0, -0.0492, 0.000468, -0.000824, 0.000559, 8.83e-05, 3.91e-05, 1.24e-05, 7.29e-07, -2.22e-06),
    10: (-67.3, -0.121, 0.0438, -0.00793, -0.000847, 0.000126, 8.15e-05, 1.2e-05, 1.08e-06, -1.16e-06),
    11: (-236.0, -0.343, 0.193, -0.0569, 0.0095, -0.000399, -0.000234, 5.13e-05, -1.39e-06, -3.63e-07),
    12: (-23.9, -0.108, 0.0481, -0.0127, 0.00207, -7.25e-05, -3.65e-05, 4.05e-06, 2.08e-07, -3.35e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.661, 0.581, 1.5444),  # 1
    (1.824, 0.057, None),
    (2.917, 0.21, 1.5444),
    (13.646, 0.264, None),
    (14.619, 0.395, 1.661),  # 5
    (3.449, 0.137, None),
    (-6.909, 0.409, 1.7504),
    (-1.881, 0.497, None),
    (30.353, 0.692, 1.5444),
    (-11.964, 0.245, None),  # 10
    (3.76, 0.414, 1.5346),
    (1.66, 0.54, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.201, None),  # 14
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
