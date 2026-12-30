"""Wide-angle lens, 6 elements, 1.216 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.061  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.010692, -0.0060533, 0.0010291, -5.7869e-05, 0.0),
    4: (-0.31979, -0.0077877, 0.043438, -0.048994, 0.010893, 0.0),
    5: (0.0, -0.014406, 0.007701, -0.024962, 0.0090226, 0.0),
    6: (0.0, 0.015956, -0.013966, 0.0019556, 0.0011704, 0.0),
    8: (0.0, 0.052317, -0.0013799, -0.025696, 0.018067, 0.0),
    9: (0.0, 0.071073, 0.030487, -0.086434, 0.049762, 0.0),
    10: (0.0, -0.12261, 0.080645, -0.083711, 0.032647, 0.0),
    11: (0.0, -0.17487, 0.090688, -0.028629, 0.0024117, 0.0),
    12: (0.0, -0.070154, 0.013374, 0.0015503, -0.00079554, 0.0),
    13: (-0.45102, 0.015063, -0.0021784, 0.0029109, -0.0022937, 0.00058972),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.569, 1.3, 1.589),  # 1
    (3.65, 2.15, None),
    (98.624, 0.7, 1.544),
    (1.338, 1.351, None),
    (-27278.203, 1.1, 1.64),  # 5
    (-2.518, 0.6, None),
    (0.0, 0.3, None),
    (7.814, 1.0, 1.544),
    (-1.547, 0.1, None),
    (-2.822, 0.6, 1.64),  # 10
    (1.833, 0.1, None),
    (2.382, 1.72, 1.544),
    (-1.766, 1.408, None),
    (0.0, 0.7, 1.5168),
    (0.0, 0.322832, None),  # 15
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
