"""Miniature camera lens, 5 elements, 3.606 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.65656, -0.014216, -0.013117, -0.10406, 0.13064, -0.11252, -0.06681),
    3: (13.506, -0.022038, -0.10923, 0.037304, 0.024526, -0.11869, 0.049041),
    5: (-36.723, 0.059024, -0.0043148, 0.016533, 0.0084864, -0.11901, -0.0091351),
    6: (57.774, -0.1179, -0.038648, 0.28642, 0.039531, -0.17815, -0.036855),
    7: (-59.51, -0.17415, 0.011895, 0.10577, -0.015155, 0.051844, -0.040371),
    8: (-15.464, -0.014454, -0.10705, 0.028055, 0.011982, -0.0049114, -0.018938),
    9: (0.86647, 0.14232, -0.11035, 0.061104, -0.0046313, -0.013934, 0.006473),
    10: (-12.956, -0.13007, 0.020891, 0.0052845, -0.00097651, -0.00014211, 2.6061e-05),
    11: (-5.5627, -0.06422, 0.018708, -0.0049574, 0.00087684, -9.6436e-05, 4.9518e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.14, None),  # 1
    (1.7101, 0.61, 1.5441),
    (-6.5804, 0.088, None),
    (0.0, 0.22, 1.6504),
    (3.5416, 0.3034, None),  # 5
    (-6.8051, 0.4288, 1.5441),
    (-2.9375, 0.2539, None),
    (-1.4302, 0.35, 1.6504),
    (-1.9394, 0.2541, None),
    (1.619, 0.8446, 1.5348),  # 10
    (1.181, 0.2921, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.671, None),  # 13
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
