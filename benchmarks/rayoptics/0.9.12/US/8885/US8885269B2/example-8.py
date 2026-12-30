"""Miniature camera lens, 5 elements, 3.2 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.464539, -0.04758199, 0.384154, -1.54552, 1.932628, 3.801484, -14.8664, 17.23353, -13.91748, 24.00635, -26.43375, 7.356121, -8.644737, 22.53806, -11.9776),
    2: (7.319879, -0.05581435, 0.2386275, -0.7841293, -0.6977734, 6.601763, -10.67429, 2.226452, 5.971572, 2.249749, 0.5909066, -31.66254, 46.85118, -26.27494, 5.229894),
    3: (-41.23935, 0.01863572, -0.5246365, 2.549359, -9.757626, 19.37784, -14.79354, -9.16502, 12.81933, 21.1697, -33.52315, 11.3338, -11.90137, 22.68503, -10.46881),
    4: (-14.45785, -0.01061035, -0.1675133, 0.8655912, -2.421004, 3.183416, -1.141649, 0.5450139, -7.661197, 12.61933, -1.796204, -10.87703, 8.20613, -0.7087568, -0.6638547),
    5: (-4.826581, -0.04869543, 0.03160243, -0.6039007, 0.8839463, 1.231919, -3.665309, 1.139417, 3.029848, -1.525175, -1.839187, 1.519032, -0.5816808, 0.6492108, -0.3017526),
    6: (-92.58203, 0.03447048, -0.3202334, 1.089281, -3.111828, 4.479258, -3.048557, 2.390997, -5.953845, 7.393788, -3.110346, 0.1354039, -0.9541798, 1.232116, -0.3663487),
    7: (-5.546853, 0.005020045, -0.1620384, 0.1945834, -0.3654403, 0.7828323, -0.9337193, 0.7151202, -0.4784799, 0.1667267, 0.05869336, -0.0630996, 0.0253858, -0.01149565, 0.002674294),
    8: (-5.198571, -0.02879053, -0.2139481, 0.3171986, -0.03100586, -0.2148859, 0.2522698, 0.00442706, -0.2105921, 0.1675954, -0.08572445, 0.04877627, -0.02059923, 0.003983599, -0.0001840481),
    9: (-39.177, 0.01954424, -0.7521001, 0.5032388, 0.74979, -1.070847, 0.1490646, 0.3620385, -0.1445923, 0.00370943, -0.02721586, 0.01642477, 0.003470656, -0.003455159, 0.0005269217),
    10: (-5.604649, 0.1173537, -0.5137729, 0.4536884, -0.08090179, -0.04206901, -0.08114489, 0.1074496, -0.0250356, -0.02233274, 0.01917256, -0.007501788, 0.001919338, -0.0003113568, 2.288542e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6566, 0.5429, 1.533914),  # 1
    (5.2718, 0.2253, None),
    (5.5522, 0.35, 1.633506),
    (2.4746, 0.1876, None),
    (3.5818, 0.4337, 1.533914),  # 5
    (3.371, 0.174, None),
    (4.855, 0.6945, 1.533914),
    (-1.2781, 0.214, None),
    (3.1909, 0.4252, 1.533914),
    (0.8354, 0.5247, None),  # 10
    (0.0, 0.11, 1.51633),
    (0.0, 0.408486, None),  # 12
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
