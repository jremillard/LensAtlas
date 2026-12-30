"""Camera lens, 6 elements, 1.35 mm, f/2.0. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.068  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.040069111, -0.0010909752, -0.0013279741, -0.00029995516, -3.4295467e-05, 2.5779545e-06, 2.7220272e-06, 9.6435612e-07, 2.2888744e-07, 3.2384867e-08, -4.0320178e-09, -4.0453984e-09, -1.5185435e-09, -3.3545315e-10, -1.9409567e-11, 3.5294468e-11, 6.9043377e-12, -1.1648345e-12),
    4: (-1.0, 0.082560885, -0.030360645, 0.022741841, 0.0096717044, 0.00024785786, -0.0012229525, -0.00072553014, -0.00028896308, -8.1722105e-05, -9.5466925e-06, 7.281951e-06, 6.389082e-06, 3.5068963e-06, 1.2056015e-06, 1.5040624e-07, -1.3207801e-07, -1.0394735e-07, 9.4001663e-09),
    5: (-1.0, 0.0008745659, 0.020155204, 0.00232533, 0.0019642746, 0.00057665814, -0.0003116091, -0.0002569358, -3.6940471e-05, 4.474164e-05, 2.9790932e-05, 7.5334511e-06, -2.0806878e-06, -3.2571365e-06, -1.8064487e-06, -3.7060931e-07, 1.9736093e-07, 2.3130887e-07, -4.9879361e-08),
    6: (-1.0, -0.0010692445, 0.020303446, 0.0085300591, -0.015532655, 0.015380491, 0.019831757, -0.0028620761, -0.020873767, -0.01692473, 0.01482703, -0.016216016, 0.084843674, -0.073921216, -0.034462017, 0.12026944, -0.11095025, 0.040575315, -0.0025535099),
    12: (-1.0, 0.0037095217, -0.0080479542, 0.00040113299, 0.00048901267, 0.00012037604, 1.6800157e-05, 8.7837836e-07, -4.1257802e-07, -3.648759e-07, -2.3990376e-07, -1.633899e-07, -6.9089596e-08, -1.5089532e-08, 4.9984567e-09, 8.3139381e-09, 3.9165007e-09, -4.8590675e-10, -5.8108764e-10),
    13: (-1.0, -0.0031701632, 0.014949781, -0.0016526096, -0.00076448035, 7.7806763e-06, 9.0411191e-05, 3.3260105e-05, 6.2991049e-06, -1.3334462e-06, -1.2835506e-06, -4.3091334e-07, -1.1541086e-08, 8.5485572e-08, 6.5289266e-08, -2.3251194e-08, 9.4758948e-09, -6.0155654e-09, 8.249449e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.902, 1.1, 1.8348),  # 1
    (4.4051, 2.28419, None),
    (-12.6079, 1.04, 1.5339),
    (1.9862, 1.16, None),
    (3.0722, 2.7, 1.5836),  # 5
    (11.8857, 0.37412, None),
    (0.0, 0.3, None),
    (6.5423, 2.65028, 1.755),
    (-3.0399, 0.2, None),
    (-3.7244, 0.8, 1.9229),  # 10
    (0.0, 0.15, None),
    (6.0446, 2.18621, 1.5339),
    (-2.2636, 0.15, None),
    (0.0, 0.3, 1.5168),
    (0.0, 2.4612, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
