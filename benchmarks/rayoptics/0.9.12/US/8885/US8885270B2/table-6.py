"""Miniature camera lens, 4 elements, 4.09 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.35079, 0.0054384, -0.0093758, 0.0067299, 0.0033136, 0.0, 0.0, 0.0),
    3: (7.2675, 0.045938, -0.070962, 0.091426, -0.024161, 0.0, 0.0, 0.0),
    4: (-7.493, -0.044538, -0.041307, 0.075935, -0.00086915, -0.01554, 0.0, 0.0),
    5: (-2.9139, -0.01764, 0.026285, -0.025742, 0.0459, -0.019641, 0.0, 0.0),
    6: (-6898.1, 0.020614, -0.015379, 0.012847, -0.004065, 0.00046243, 0.0, 0.0),
    7: (-5.7775, -0.066796, 0.056108, -0.035663, 0.01647, -0.0032403, 4.8988e-05, 3.8618e-05),
    8: (-9.2343, -0.13915, 0.032207, -0.0029637, 0.00055955, -0.00015757, 1.4149e-05, 0.0),
    9: (-3.9719, -0.086033, 0.028001, -0.0074526, 0.0013072, -0.00012455, 4.7834e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (2.063, 0.593, 1.5447),
    (-13.004, 0.05, None),
    (2.569, 0.288, 1.632),
    (1.324, 0.964, None),  # 5
    (79.139, 0.899, 1.5447),
    (-2.581, 0.592, None),
    (1.758, 0.51, 1.5447),
    (1.032, 0.7, None),
    (0.0, 0.145, 1.5163),  # 10
    (0.0, 0.360249, None),  # 11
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
