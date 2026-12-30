"""Miniature camera lens, 6 elements, 5.35 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-92.5, -0.000843119, -0.00100948, 2.85035e-05, 4.57584e-05, -7.45152e-06, 0.0),
    4: (-10.162, -0.00522554, 0.000694189, -0.00013609, -1.86765e-05, 0.0, 0.0),
    8: (0.0, -0.00185022, -0.000119403, -6.68767e-06, 4.98962e-07, 0.0, 0.0),
    9: (0.0, -0.00453856, 0.00173429, -0.000375978, 3.80547e-05, -1.04693e-06, -3.32079e-08),
    10: (0.0, -0.00118613, 0.00345615, -0.0010219, 0.000119018, -4.85957e-06, 0.0),
    11: (-0.3701, -0.00362144, 0.0051004, -0.00105915, 7.12627e-05, 0.0, 0.0),
    12: (-6.08, -0.00104252, 0.000225087, 2.69655e-05, -3.95341e-06, 0.0, 0.0),
    13: (0.0, -0.0101015, 7.35863e-05, 9.26693e-06, 3.91117e-06, -6.82577e-07, 2.31176e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.955, 1.57, 1.51633),  # 1
    (2.728, 0.81, None),
    (11.857, 1.27, 1.6379),
    (7.551, 0.21, None),
    (0.0, 0.39, None),  # 5
    (123.611, 4.0, 1.804),
    (-5.898, 0.1, None),
    (4.188, 2.27, 1.535),
    (-7.603, 0.1, None),
    (-15.212, 0.75, 1.6379),  # 10
    (3.584, 1.18, None),
    (3.876, 2.35, 1.535),
    (6.803, 0.3, None),
    (0.0, 0.5, 1.5168),
    (0.0, 1.193002, None),  # 15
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
