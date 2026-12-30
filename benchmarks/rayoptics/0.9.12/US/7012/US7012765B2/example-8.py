"""Camera lens, 4 elements, 5.53 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.16924, 0.0030054, 0.0029171, -0.0013621, 0.0, 0.0),
    2: (100.0, -0.012464, -0.006245, -0.0086859, 0.0, 0.0),
    4: (3.1085, 0.0087226, -0.0076214, 0.030388, 0.0, 0.0),
    5: (23.273, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (12.6, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.2935, -0.037669, 0.0087035, -0.0011507, 0.00020365, -9.6404e-06),
    8: (0.43253, -0.027834, 0.0057856, -0.00057795, 2.6377e-05, -3.4301e-07),
    9: (-6.7677, -0.022294, 0.0026575, -0.00020245, 9.4731e-06, -1.7258e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.617, 1.2, 1.58913),  # 1
    (11.119, 0.18, None),
    (0.0, 0.66, None),
    (-2.219, 0.7, 1.583),
    (-7.883, 0.2, None),  # 5
    (-9.908, 1.59, 1.5318),
    (-1.337, 0.1, None),
    (6.225, 0.88, 1.5318),
    (1.561, 0.8, None),
    (0.0, 0.3, 1.51633),  # 10
    (0.0, 0.2, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.9921203, None),  # 13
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
