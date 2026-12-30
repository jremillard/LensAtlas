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
    2: (0.37954, 0.00042487, -0.0058565, 0.0029946, 0.004004, 0.0, 0.0, 0.0),
    3: (50.0, 0.03681, -0.068088, 0.099686, -0.030795, 0.0, 0.0, 0.0),
    4: (-9.8054, -0.038873, -0.041122, 0.079571, 0.0071123, -0.023859, 0.0, 0.0),
    5: (-2.7418, -0.021715, 0.027806, -0.016153, 0.048907, -0.025155, 0.0, 0.0),
    6: (5512.9, 0.0088868, -0.013257, 0.011592, -0.0041505, 0.0004241, 0.0, 0.0),
    7: (-5.4244, -0.07785, 0.056741, -0.035018, 0.016195, -0.0033737, 3.8167e-05, 4.7113e-05),
    8: (-10.923, -0.15245, 0.038133, -0.0029435, 0.00044349, -0.00020516, 2.2549e-05, 0.0),
    9: (-4.2062, -0.080572, 0.025434, -0.0067765, 0.0012331, -0.00012285, 4.8562e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.032, None),  # 1
    (1.951, 0.566, 1.5447),
    (-17.056, 0.05, None),
    (2.894, 0.254, 1.632),
    (1.455, 1.065, None),  # 5
    (-120.951, 0.902, 1.5447),
    (-2.489, 0.51, None),
    (1.852, 0.547, 1.5447),
    (1.027, 0.7, None),
    (0.0, 0.145, 1.5163),  # 10
    (0.0, 0.353631, None),  # 11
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
