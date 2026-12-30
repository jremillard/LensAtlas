"""Camera lens, 6 elements, 1.35 mm, f/2.0. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.067  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.037551531, -0.0012892048, -0.0013302647, -0.00029256774, -2.902221e-05, 4.2228128e-06, 3.1139496e-08, 1.0294459e-06, 2.3052006e-07, 2.7683302e-08, -5.2173746e-09, -4.7459452e-09, -1.6959921e-09, -3.6295172e-10, -1.4528507e-11, 4.0903279e-11, 8.7476565e-12, -1.3621097e-12),
    4: (-1.0, 0.080359552, -0.03212146, 0.022191449, 0.0095559299, 0.00027167009, -0.0011884789, -0.00070610793, -0.00028067345, -7.6680267e-05, -8.44221e-08, 7.6874514e-06, 7.0298694e-06, 3.5287852e-06, 1.1899077e-06, 1.2808857e-07, -1.4480953e-07, -1.0667854e-07, 1.0583634e-08),
    5: (-1.0, -0.00073639082, 0.021768367, 0.0020504466, 0.001496187, 0.00048446076, -0.00029568921, -0.00024016807, -3.3391941e-05, 4.2491904e-05, 2.7082304e-05, 5.9213419e-06, -2.7338979e-06, -3.4002279e-06, -1.7665238e-06, -3.019624e-07, 2.4621297e-07, 2.4299686e-07, -5.9144405e-08),
    6: (-1.0, -0.0012031605, 0.020753176, 0.011235278, -0.021121387, 0.01172283, 0.021126024, 0.00023204559, -0.018841767, -0.01753039, 0.012960253, -0.018593865, 0.083206254, -0.07338124, -0.033162449, 0.12103157, -0.10995504, 0.04078907, -0.0037440283),
    12: (-1.0, 0.0025501041, -0.0081338797, 0.00036277463, 0.00041568374, 7.2781037e-05, -3.2532707e-06, -5.0506636e-06, -1.3565631e-06, -1.401539e-07, 2.7436323e-08, -3.066247e-08, -2.6139702e-08, -8.3148057e-09, 2.4139814e-09, 5.6444952e-09, 2.6279788e-09, -1.0468448e-09, -2.8130423e-10),
    13: (-1.0, -0.00067882388, 0.014529059, -0.0019449092, -0.00082324579, 7.7504874e-06, 8.9265676e-05, 3.1465481e-05, 4.6781939e-06, -2.2174023e-06, -1.6568921e-06, -5.5400788e-07, -4.2760435e-08, 6.2048172e-08, 6.7894662e-08, -2.1302783e-08, 1.0544992e-08, -5.8603043e-09, 8.1807959e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.3524, 1.1, 1.7725),  # 1
    (4.4984, 2.35679, None),
    (-11.3495, 1.04, 1.5339),
    (2.1197, 1.0821, None),
    (3.4613, 2.7, 1.6336),  # 5
    (9.5676, 0.4006, None),
    (0.0, 0.3, None),
    (6.9466, 2.65027, 1.755),
    (-3.2558, 0.2, None),
    (-4.6898, 0.8, 1.9229),  # 10
    (0.0, 0.15, None),
    (6.2734, 2.70945, 1.5339),
    (-2.2213, 2.0, None),
    (0.0, 0.70066, 1.5168),
    (0.0, 0.20776, None),  # 15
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
