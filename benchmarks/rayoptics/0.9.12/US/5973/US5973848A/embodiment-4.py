"""Projection lens, 9 elements, 20.09 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (19.072972, 5.95539e-06, -4.35982e-09, 2.57916e-12, -3.53528e-16),
    2: (3.594281, 5.99511e-06, -7.21013e-09, 6.28832e-12, -1.95026e-15),
    17: (-27.952219, 4.44726e-06, -1.67489e-08, -3.47749e-12, 1.14415e-14),
    18: (30.0, 5.67467e-06, -7.95368e-09, -7.81468e-12, 1.44074e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (169.48326, 7.0, 1.49091),  # 1
    (143.16057, 0.3, None),
    (81.47967, 2.0, 1.6968),
    (33.42615, 5.88, None),
    (59.97288, 2.0, 1.61293),  # 5
    (47.80968, 2.55, None),
    (76.91826, 2.0, 1.63854),
    (35.11541, 55.0, None),
    (41.53543, 3.5, 1.69894),
    (-604.13521, 1.99, None),  # 10
    (0.0, 25.79, None),
    (-30.31429, 2.79, 1.78472),
    (31.43325, 12.65, 1.6968),
    (-60.88761, 0.5, None),
    (48.60276, 15.0, 1.6485),  # 15
    (-69.43146, 0.3, None),
    (82.49091, 2.82, 1.49091),
    (444.10635, 6.0, None),
    (0.0, 38.0, 1.5168),
    (0.0, 9.141157, None),  # 20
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
