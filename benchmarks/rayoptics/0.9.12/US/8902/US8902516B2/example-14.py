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
    3: (-1.0, 0.038301292, -0.0013020555, -0.0012466622, -0.00029505889, -3.1002177e-05, 3.7482005e-06, 3.0486299e-06, 1.0406199e-06, 2.4297599e-07, 3.337134e-08, -4.4381748e-09, -4.3125566e-09, -1.6231903e-09, -3.6930741e-10, -2.3379546e-11, 3.569623e-11, 7.0313334e-12, -1.0661587e-12),
    4: (-1.0, 0.081476528, -0.03026584, 0.023371804, 0.0099953925, 0.00037272084, -0.0011833138, -0.00071648427, -0.00028879131, -8.3142149e-05, -1.0694879e-05, 6.6259263e-06, 6.5606052e-06, 3.3576507e-06, 1.1447504e-06, 1.2971632e-07, -1.3457211e-07, -1.0077472e-07, 1.5208511e-08),
    5: (-1.0, 0.0054458849, 0.022404489, 0.0030300218, 0.001864204, 0.00052000539, -0.00032335663, -0.00025236837, -3.0495498e-05, 4.8987603e-05, 3.1759224e-05, 8.1309274e-06, -2.0822846e-06, -3.4210113e-06, -1.95287e-06, -4.4839697e-07, 1.6565839e-07, 2.2840819e-07, -3.805732e-08),
    6: (-1.0, 0.0053186943, 0.020389408, 0.0083951141, -0.016262039, 0.016576462, 0.021866804, -0.0015067169, -0.021018727, -0.018201761, 0.01331981, -0.017854956, 0.084430365, -0.072822713, -0.034045007, 0.12154545, -0.11009769, 0.040568157, -0.0036813858),
    12: (-1.0, 0.0072131851, -0.0069864812, 0.00059346404, 0.00049420028, 0.00010756043, 1.0852771e-05, -1.0320116e-06, -8.9658128e-07, -4.3334361e-07, -2.315627e-07, -1.5786055e-07, -6.7029221e-08, -1.487114e-08, 4.839378e-09, 8.2033742e-09, 3.8516774e-09, -5.2146977e-10, -5.6827939e-10),
    13: (-1.0, 0.0013649383, 0.015911569, -0.0015122789, -0.00073084818, 2.15851e-05, 9.576804e-05, 3.4894164e-05, 6.6447647e-06, -1.3189784e-06, -1.3165378e-06, -4.5225576e-07, -2.041383e-08, 8.283922e-08, 6.5138606e-08, -2.4317763e-08, 9.7452517e-09, -6.1738542e-09, 8.7715077e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.5408, 1.1, 1.7725),  # 1
    (4.6528, 2.34575, None),
    (-12.1993, 1.04005, 1.5339),
    (2.2827, 1.15665, None),
    (3.4648, 2.32737, 1.6336),  # 5
    (7.4016, 0.5844, None),
    (0.0, 0.50011, None),
    (6.4935, 2.48664, 1.755),
    (-3.3707, 0.2, None),
    (-4.2419, 0.80001, 1.9229),  # 10
    (-30.367, 0.15, None),
    (6.9227, 2.41814, 1.5339),
    (-2.3036, 0.15, None),
    (0.0, 0.3, 1.5168),
    (0.0, 2.39381, None),  # 15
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
