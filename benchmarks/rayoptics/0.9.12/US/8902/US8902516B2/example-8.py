"""Camera lens, 6 elements, 1.36 mm, f/2.0. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.068  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.037031111, -0.0014861272, -0.0013560185, -0.00029011136, -2.8710092e-05, 4.3634779e-06, 3.1745098e-06, 1.0615327e-06, 2.3823933e-07, 2.9913863e-08, -5.9648799e-09, -4.7758941e-09, -1.7546707e-09, -3.9637625e-10, -2.675695e-11, 3.6379286e-11, 8.3203681e-12, -7.0525857e-13),
    4: (-1.0, 0.078448468, -0.02927876, 0.023649, 0.0099199619, 0.00027058858, -0.0012466776, -0.00074786239, -0.0003023665, -8.8341253e-05, -1.2380826e-05, 6.2335752e-06, 6.5617557e-06, 3.4337729e-06, 1.2053981e-06, 1.652375e-07, -1.1767163e-07, -9.3527664e-08, 1.6096763e-08),
    5: (-1.0, 0.00023280998, 0.021984603, 0.0029015955, 0.0018431919, 0.00049400076, -0.00034990523, -0.00026978555, -3.7579211e-05, 4.695347e-05, 3.1576079e-05, 8.3241877e-06, -1.9815614e-06, -3.407529e-06, -1.987432e-06, -4.7863666e-07, 1.4462068e-07, 2.2098831e-07, -3.5237048e-08),
    6: (-1.0, -0.00052097728, 0.017918477, 0.01079681, -0.016945857, 0.014549219, 0.020580418, -0.0016586591, -0.020859746, -0.017854642, 0.013540241, -0.017391205, 0.084603686, -0.07314058, -0.034009526, 0.12171736, -0.11033733, 0.040418184, -0.0037982289),
    12: (-1.0, 0.0023095486, -0.0075584884, 0.0005802242, 0.00050979171, 0.00011351559, 1.1939126e-05, -8.9233239e-07, -8.903589e-07, -4.6554419e-07, -2.5825374e-07, -1.6627289e-07, -7.0225208e-08, -1.567885e-08, 4.8039852e-09, 8.3379833e-09, 4.0062008e-09, -4.3367894e-10, -5.2634625e-10),
    13: (-1.0, -0.0024823911, 0.015173109, -0.001725959, -0.00079301496, 8.6701313e-06, 9.3965857e-05, 3.4624699e-05, 6.5160932e-06, -1.4196877e-06, -1.3768332e-06, -4.8303174e-07, -3.3615852e-08, 7.7699772e-08, 6.3253749e-08, -2.2957596e-08, 9.6126126e-09, -5.8352927e-09, 9.2242241e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.6165, 1.1, 1.7725),  # 1
    (4.335, 2.40281, None),
    (-11.6217, 1.04439, 1.5316),
    (2.0105, 1.12841, None),
    (3.4002, 2.7, 1.614),  # 5
    (12.6334, 0.34626, None),
    (0.0, 0.3, None),
    (6.2806, 2.65027, 1.6935),
    (-3.0691, 0.2, None),
    (-4.3064, 0.8, 1.9229),  # 10
    (176.873, 0.15, None),
    (5.3872, 2.64198, 1.5316),
    (-2.3075, 2.0, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.519673, None),  # 15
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
