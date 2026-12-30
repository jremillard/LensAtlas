"""Camera lens, 6 elements, 1.34 mm, f/2.0. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.067  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.036895301, -0.0014449016, -0.0013354851, -0.000285187, -2.7726578e-05, 4.5133875e-06, 3.1374421e-06, 1.015435e-06, 2.2036498e-07, 2.4393833e-08, -7.3179872e-09, -4.9529704e-09, -1.7019372e-09, -3.4229484e-10, -1.3956764e-12, 4.6113029e-11, 9.3019279e-12, -1.9893847e-12),
    4: (-1.0, 0.077675871, -0.029136598, 0.021938476, 0.0091478855, 0.00011811636, -0.0012177217, -0.00070163676, -0.00027283138, -7.3690478e-05, -5.98313e-06, 8.6992637e-06, 7.3623911e-06, 3.5841558e-06, 1.1625686e-06, 9.1745066e-08, -1.665395e-07, -1.1109243e-07, 1.2617392e-08),
    5: (-1.0, -0.0020367848, 0.023021351, 0.0021014123, 0.00122199, 0.0004029401, -0.00027115641, -0.00020895292, -1.9954111e-05, 4.4404918e-05, 2.548599e-05, 4.4349811e-06, -3.39029e-06, -3.4987623e-06, -1.6586718e-06, -1.7041461e-07, 3.1774786e-07, 2.5542954e-07, -7.982727e-08),
    6: (-1.0, -0.0007879397, 0.01943505, 0.014064488, -0.021148269, 0.010446959, 0.020710501, 0.00079811269, -0.01802098, -0.016895939, 0.013201353, -0.01823069, 0.082673021, -0.073621193, -0.032762814, 0.12032052, -0.11043471, 0.040509447, -0.0027771419),
    12: (-1.0, 0.002922155, -0.0085080988, 0.00047569663, 0.00045410782, 6.7070206e-05, -1.2792171e-05, -9.778732e-06, -2.7853207e-06, -3.2192727e-07, 1.2133844e-07, 5.2184545e-08, 1.0114388e-08, 1.1623336e-09, 2.427712e-09, 4.089623e-09, 1.6525616e-09, -1.4312864e-09, -9.7207514e-11),
    13: (-1.0, -0.00058373348, 0.014832616, -0.0021607847, -0.00086217115, 1.5584293e-05, 9.4896238e-05, 3.2885312e-05, 4.510154e-06, -2.489869e-06, -1.8000828e-06, -6.058471e-07, -5.5874525e-08, 8.092221e-08, 6.9046519e-08, -2.0734752e-08, 1.0937383e-08, -5.8611431e-09, 7.9706782e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.0756, 1.1, 1.7725),  # 1
    (4.3584, 2.30398, None),
    (-15.6992, 1.04, 1.5339),
    (2.006, 1.08063, None),
    (3.2644, 2.7, 1.6336),  # 5
    (8.4153, 0.40316, None),
    (0.0, 0.3, None),
    (7.1573, 2.65027, 1.755),
    (-3.1856, 0.2, None),
    (-4.6223, 0.8, 1.9229),  # 10
    (0.0, 0.15, None),
    (5.9317, 2.77086, 1.5339),
    (-2.2494, 2.0, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.40576, None),  # 15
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
