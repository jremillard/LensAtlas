"""Miniature camera lens, 6 elements, 7.16 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 4
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.0015251, 2.3529e-05, -0.00015014, 1.2791e-05, 5.6189e-07),
    3: (0.0, 0.006343, -0.0037644, 0.00074794, -2.6608e-05, 0.0),
    6: (0.0, 0.0075599, -0.0041007, 0.00079779, 1.9304e-05, -1.6149e-05),
    7: (1293500.0, -0.0097499, -0.0036634, 0.00059465, 1.1285e-06, -5.5008e-06),
    8: (0.0, -0.0044689, -0.0036925, 0.00038892, 3.2468e-05, 5.0219e-06),
    9: (0.0, 0.006343, -0.0020212, 0.00076024, -0.00020097, 2.9263e-05),
    10: (0.0, -0.0073741, -0.00048415, 3.7113e-05, -1.5671e-05, 0.0),
    11: (0.0, -0.0067124, -0.00052755, -1.7824e-05, -2.0933e-05, 0.0),
    12: (0.0, -4.4577e-05, -0.0029062, 0.0005831, -7.006e-05, 0.0),
    13: (-5.2396, -0.030458, 0.0087602, -0.001985, 0.00025387, -1.2538e-05),
    15: (0.0, -0.021011, 0.0024645, -4.8044e-05, -6.1977e-06, 2.3056e-07),
    16: (-6.8184, -0.011343, 0.0012755, -9.131e-05, 3.1681e-06, -4.141e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (3.75, 1.132, 1.531),
    (160.038, 0.04, None),
    (0.0, 0.007, None),
    (0.0, 0.04, None),  # 5
    (26.878, 1.0, 1.531),
    (-3053.126, 0.068, None),
    (39.683, 0.45, 1.633),
    (5.254, 0.378, None),
    (5.405, 0.737, 1.544),  # 10
    (6.329, 0.542, None),
    (-38.312, 1.838, 1.544),
    (-1.731, 0.168, None),
    (0.0, 0.0, None),
    (-18.584, 1.0, 1.544),  # 15
    (1.823, 0.57, None),
    (0.0, 0.5, 1.517),
    (0.0, 1.09, None),  # 18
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
