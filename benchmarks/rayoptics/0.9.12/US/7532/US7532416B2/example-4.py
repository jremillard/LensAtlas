"""Miniature camera lens, 3 elements, 4.995 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (25.8465, -0.0653643, -0.0570615, 0.00512728, -0.100546, 0.0101476, 0.127524, -0.143226),
    3: (1.35899, -0.028402, -0.0137565, -0.00867808, 0.0146609, -0.00202273, -0.00668782, 0.00246902),
    4: (-0.859214, 0.129496, -0.0483813, -0.0465824, 0.170338, -0.190674, 0.100189, -0.0202053),
    5: (3.54447, 0.0175573, 0.0151694, 0.0101856, -0.00675128, -0.000234773, 0.000913041, -0.000171567),
    6: (-7.61925, -0.00900511, 0.000682672, 0.000187463, -6.52365e-05, 4.93797e-06, -7.56999e-08, -7.47629e-09),
    7: (2.31319, -0.0159024, 0.00173506, -0.000504314, 5.83937e-05, -3.22142e-06, 1.2281e-07, -7.2916e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.35, None),  # 1
    (5.13176, 1.1858, 1.60602),
    (-2.0626, 0.6495, None),
    (-0.95563, 0.9102, 1.58387),
    (-4.58256, 0.3929, None),  # 5
    (2.19872, 2.0549, 1.53116),
    (7.86594, 0.3, None),
    (0.0, 0.43, 1.51633),
    (0.0, 1.143687, None),  # 9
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
