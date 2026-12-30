"""Projection television lens with plastic aspheres, 11.76 mm F/3, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 858.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (35.99297, 3.550727e-05, -8.608519e-08, 1.234223e-10, -6.299764e-14, -1.204586e-17, 2.133438e-20),
    2: (-16.67316, 3.890915e-05, -1.305022e-07, 2.352367e-10, -1.601313e-13, -2.449284e-18, 3.279995e-20),
    17: (-96.396, 2.032791e-06, -1.338339e-07, -1.477365e-10, 2.661889e-12, -9.91988e-15, 1.195667e-17),
    18: (-4.653719, 3.755977e-06, -3.333157e-08, -4.677662e-10, 3.349598e-12, -9.915828e-15, 9.690964e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-509.144, 4.0, 1.491),  # 1
    (501.634, 0.2498593, None),
    (37.54287, 2.1, 1.804),
    (21.76233, 10.76568, None),
    (2231.883, 3.135127, 1.712995),  # 5
    (35.37868, 18.25084, None),
    (313.367, 17.00064, 1.816),
    (1909.378, 15.55713, None),
    (33.12202, 3.0, 1.80518),
    (201.5731, 8.016883, None),  # 10
    (0.0, 15.17681, None),
    (-22.02969, 1.499535, 1.846658),
    (22.02969, 6.6, 1.804),
    (-62.34574, 2.161838, None),
    (41.2278, 8.0, 1.8042),  # 15
    (-45.19019, 0.2527504, None),
    (83.1779, 3.280524, 1.491),
    (-136.2782, 5.05, None),
    (0.0, 26.0, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.74, 1.471693),
    (0.0, 1.553551, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
