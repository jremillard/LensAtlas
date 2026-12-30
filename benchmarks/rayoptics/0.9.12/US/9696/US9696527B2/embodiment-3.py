"""Projection lens, 6 elements, 11.4 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.58  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-23.189, 0.00096213, -1.677e-05, 2.9495e-07, -2.8612e-09, 1.3917e-11),
    2: (10.421, 0.0017246, -4.0045e-05, 9.2484e-07, 0.0, 0.0),
    3: (-0.82103, 8.1383e-05, 3.4126e-06, -8.8255e-07, 6.1889e-08, -7.892e-10),
    4: (-3.6533, 0.0013797, -3.7598e-05, 9.6977e-07, 0.0, 0.0),
    9: (40.785, 0.0001759, -3.2927e-06, 1.5225e-08, 4.9019e-10, -1.3351e-11),
    10: (0.464, 0.00022535, 3.1789e-07, 3.124e-08, 2.7552e-10, -3.6157e-12),
    11: (-0.97562, 2.3645e-05, -5.5961e-07, 3.2395e-09, -1.4711e-11, -3.7821e-12),
    12: (13.129, 7.5847e-06, -2.9991e-07, -2.3462e-08, -2.0893e-10, 1.2476e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (299.039, 4.918, 1.53116),  # 1
    (29.775, 0.1, None),
    (4.766, 2.2, 1.61422),
    (5.07, 5.734, None),
    (0.0, 1.515, None),  # 5
    (-5.453, 1.2, 1.80809),
    (448.529, 3.5, 1.83481),
    (-11.1, 0.1, None),
    (78.659, 3.767, 1.53116),
    (-9.705, 0.1, None),  # 10
    (10.321, 4.0, 1.53116),
    (47.943, 0.5, None),
    (0.0, 13.0, 1.7433),
    (0.0, 0.5, None),
    (0.0, 1.1, 1.5),  # 15
    (0.0, 0.3, None),  # 16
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
