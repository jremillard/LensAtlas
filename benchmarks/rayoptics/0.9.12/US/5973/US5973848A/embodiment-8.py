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
    1: (17.041178, 5.91051e-06, -4.87677e-09, 3.02565e-12, -3.40027e-16),
    2: (0.986328, 6.21784e-06, -9.17537e-09, 9.3619e-12, -3.2204e-15),
    17: (-29.95162, 6.65213e-06, -1.90228e-08, -9.91913e-12, 1.83491e-14),
    18: (30.0, 8.99955e-06, -1.29477e-08, -1.00556e-11, 1.85599e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (164.02814, 7.0, 1.49091),  # 1
    (139.13222, 0.3, None),
    (81.27125, 2.0, 1.6968),
    (33.51374, 7.13, None),
    (76.74242, 2.0, 1.61293),  # 5
    (46.43924, 1.53, None),
    (59.69807, 2.0, 1.63854),
    (35.34112, 55.0, None),
    (42.28191, 4.0, 1.69894),
    (-498.63001, 2.15, None),  # 10
    (0.0, 26.03, None),
    (-30.0967, 3.01, 1.78472),
    (32.81563, 12.45, 1.6968),
    (-59.44211, 0.5, None),
    (47.9845, 15.0, 1.63854),  # 15
    (-69.20724, 0.3, None),
    (88.27549, 2.78, 1.49091),
    (643.08057, 6.0, None),
    (0.0, 38.0, 1.5168),
    (0.0, 9.140723, None),  # 20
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
