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
    3: (-1.0, 0.040338046, -0.0010743021, -0.0013340914, -0.00030300139, -3.5147716e-05, 2.3942538e-06, 2.6923338e-06, 9.6321333e-07, 2.3044629e-07, 3.3222817e-08, -3.7445771e-09, -3.9352154e-09, -1.4883284e-09, -3.2778828e-10, -1.7169096e-11, 3.4964233e-11, 6.7873782e-12, -1.2105185e-12),
    4: (-1.0, 0.082006053, -0.030966821, 0.022600377, 0.0097052044, 0.00028607614, -0.0012051468, -0.00072016083, -0.00028843184, -8.2443878e-05, -1.0291323e-05, 6.7878911e-06, 6.6186647e-06, 3.3789865e-06, 1.1545893e-06, 1.3587984e-07, -1.3175931e-07, -9.9572847e-08, 1.4561404e-08),
    5: (-1.0, -0.00041031457, 0.018655539, 0.0023662765, 0.0018452264, 0.00056034979, -0.00030563804, -0.00025133363, -3.4860208e-05, 4.4771475e-05, 2.9191842e-05, 6.9740336e-06, -2.4342311e-06, -3.4355531e-06, -1.3795784e-06, -3.9305727e-07, 1.9372832e-07, 2.3498032e-07, -4.5838906e-08),
    6: (-1.0, -0.00084164986, 0.019303764, 0.0083087206, -0.01515956, 0.014903042, 0.018619237, -0.0040107532, -0.021523904, -0.016916637, 0.01522042, -0.015867659, 0.085456845, -0.073423461, -0.034403288, 0.12048389, -0.11096351, 0.040239417, -0.003177188),
    12: (-1.0, 0.0027056963, -0.0083331435, 0.00035915384, 0.0004903799, 0.00012396396, 1.8357634e-05, 1.3536371e-06, -2.9365113e-07, -3.372578e-07, -2.3199793e-07, -1.5993614e-07, -6.7321062e-09, -1.4274329e-08, 5.2956273e-09, 8.3771209e-09, 3.9001134e-09, -5.1492254e-10, -6.072291e-10),
    13: (-1.0, -0.0037165884, 0.014720134, -0.0016720482, -0.00076194511, 8.0443566e-06, 9.0020119e-05, 3.3078743e-05, 6.2839651e-06, -1.3033089e-06, -1.2571666e-06, -4.1616396e-07, -4.9188042e-09, 8.8011678e-08, 6.6092828e-08, -2.3077283e-08, 9.4788573e-09, -6.047012e-09, 7.9923495e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.9561, 1.1, 1.7725),  # 1
    (4.3867, 2.28987, None),
    (-12.3083, 1.04, 1.5339),
    (1.9729, 1.16578, None),
    (3.313, 2.7, 1.6336),  # 5
    (10.4808, 0.30827, None),
    (0.0, 0.3, None),
    (6.5165, 2.65028, 1.755),
    (-3.1039, 0.2, None),
    (-4.1171, 0.8, 1.9229),  # 10
    (0.0, 0.15, None),
    (5.9265, 2.13612, 1.5339),
    (-2.3234, 2.0, None),
    (0.0, 0.55, 1.5168),
    (0.0, 0.37984, None),  # 15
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
