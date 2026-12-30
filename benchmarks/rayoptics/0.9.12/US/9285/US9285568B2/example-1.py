"""Miniature camera lens, 6 elements, 3.708 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (0.316839, 0.0, -0.0196032, 0.0, 0.0173124, 0.0, -0.100213, 0.0, 0.13068, 0.0, -0.0928132),
    4: (0.0, 0.0, -0.00608055, 0.0, -0.0558489, 0.0, -0.0806192, 0.0, 0.0894223, 0.0, -0.0421942),
    5: (13.014, 0.0177935, -0.0426499, -0.121022, 0.702528, -1.54637, 1.34423, -0.509146, 0.105387, 0.0, 0.0),
    6: (0.0, 0.0229128, -0.0266675, 0.00572215, 0.0342813, 0.052091, -0.012255, -0.233072, 0.209899, 0.0, 0.0),
    7: (23.746, -0.0113057, -0.0950721, -0.0742136, 0.158359, 0.104369, -0.318413, 0.216049, -0.0569763, 0.0, 0.0),
    8: (0.0, -0.0225512, -0.244682, 0.134087, -0.025195, -0.00890434, 0.0288665, 0.00737149, -0.0121255, 0.0, 0.0),
    9: (0.0, -0.0404801, -0.0695076, 0.058534, -0.0550717, 0.00223923, 0.0118396, 0.0106772, -0.0051006, -0.00334381, 0.00136607),
    10: (0.0, -0.0412267, 0.144475, 0.0147376, -0.0304612, -0.00556214, 0.00072552, 0.00157601, 0.000789481, -6.95023e-06, -0.000189818),
    11: (-0.689277, -0.18048, 0.0971981, 0.00445443, 0.00165896, -0.00143203, -0.000441256, -3.62954e-05, -2.19269e-05, 0.0, 0.0),
    12: (-72.6036, 0.211306, -0.358989, 0.22283, -0.0503009, -0.00626272, 0.00308856, 0.000377928, -0.000154655, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.531, 0.334, 1.5346),  # 1
    (3.709, 0.1, None),
    (7.536, 0.36, 1.5346),
    (-9.351, 0.134, None),
    (-9.705, 0.355, 1.6349),  # 5
    (7.046, 0.4, None),
    (14.839, 0.4, 1.6349),
    (5.138, 0.22, None),
    (3.328, 0.533, 1.5346),
    (-2.22, 0.488, None),  # 10
    (-3.528, 0.41, 1.5346),
    (2.029, 0.21, None),
    (0.0, 0.1, 1.5168),
    (0.0, 0.469, None),  # 14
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
