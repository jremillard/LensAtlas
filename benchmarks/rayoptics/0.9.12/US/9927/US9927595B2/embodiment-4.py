"""Miniature camera lens, 5 elements, 2.555 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.54255, -0.021033, -0.079912, 0.21524, -0.050824, -1.041, 0.65694, 0.40672),
    2: (-13.044, 0.11591, 0.05302, -0.5769, 0.26129, 0.0, 0.0, 0.0),
    4: (-73.607, 0.025467, 0.612, -2.1788, 2.0538, -0.26718, 0.0, 0.0),
    5: (-7.0628, 0.033995, 0.50809, -1.2817, 0.50965, 1.523, -2.0862, 0.72356),
    6: (-70.494, -0.1505, 0.13562, -0.058089, 0.23831, 0.53146, -0.50504, -0.078466),
    7: (23.069, -0.13394, 0.0093223, -0.16912, 0.19707, 0.38709, -0.48903, 0.55613),
    8: (0.0, 0.004748, -0.0049994, 0.069145, -0.14701, -0.0048372, 0.068039, -0.013239),
    9: (-3.7978, -0.17158, 0.29052, -0.15408, 0.0051273, 0.021992, -0.0018385, -0.0029307),
    10: (90.0, -0.13109, 0.03352, 0.0030882, -0.0012914, -6.1803e-05, 6.41e-05, -1.8627e-05),
    11: (-6.1992, -0.11826, 0.049462, -0.017089, 0.0027101, -0.00013841, -3.7874e-06, 5.82e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6796, 0.3405, 1.544),  # 1
    (-4.1385, 0.02, None),
    (0.0, 0.0199, None),
    (2.8044, 0.2, 1.636),
    (1.1158, 0.2821, None),  # 5
    (6.1565, 0.3205, 1.544),
    (-7.4985, 0.445, None),
    (-2.8115, 0.4753, 1.544),
    (-0.7672, 0.2695, None),
    (24.9216, 0.297, 1.582),  # 10
    (0.8717, 0.3985, None),
    (0.0, 0.175, 1.517),
    (0.0, 0.2566, None),  # 13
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
