"""Camera lens, 6 elements, 1.32 mm, f/2.0. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.037811555, -0.0016160127, -0.0014095377, -0.0003022191, -3.0735246e-05, 4.1828658e-06, 3.2034393e-06, 1.0786706e-06, 2.498509e-07, 3.3807961e-08, -4.7299349e-09, -4.493693e-09, -1.7003329e-09, -3.8849878e-10, -2.6709783e-11, 3.497298e-11, 7.1825777e-12, -6.1501468e-13),
    4: (-1.0, 0.074931771, -0.031633167, 0.023119481, 0.010008256, 0.00040057849, -0.001175356, -0.00071891984, -0.00029310423, -8.6296934e-05, -1.2451591e-06, 5.8162544e-06, 6.240799e-06, 3.2559166e-06, 1.1256385e-06, 1.3622319e-07, -1.2526405e-07, -9.4629348e-08, 2.1467086e-08),
    5: (-1.0, -0.0051131479, 0.022074704, 0.0030719775, 0.0018526233, 0.00045609354, -0.00036753804, -0.00027270189, -3.6915445e-05, 4.7574047e-05, 3.1912358e-05, 8.4495446e-06, -2.0043911e-06, -3.4761417e-06, -2.0322497e-06, -4.9246045e-07, 1.4161194e-07, 2.2618228e-07, -2.8477257e-08),
    6: (-1.0, -0.00089411174, 0.019405032, 0.010981925, -0.017212328, 0.013724146, 0.019615554, -0.0023819658, -0.020798381, -0.017378631, 0.014245183, -0.017196294, 0.084967937, -0.072935404, -0.033625789, 0.1201224, -0.11045902, 0.040359007, -0.0034225506),
    12: (-1.0, 0.0043154744, -0.0070669105, 0.00061739432, 0.00049263058, 0.00010668437, 1.1207469e-05, -2.9527996e-07, -4.198021e-07, -2.5621751e-07, -1.9072134e-07, -1.5462652e-07, -7.2535581e-08, -1.9075035e-08, 2.8798823e-09, 7.5834395e-09, 3.8142324e-09, -4.2353527e-10, -4.5096091e-10),
    13: (-1.0, -1.4811408e-05, 0.015681532, -0.0017239449, -0.00079108696, 1.186622e-05, 9.5240445e-05, 3.518562e-05, 6.7433629e-06, -1.3068711e-06, -1.3247424e-06, -4.6145349e-07, -2.6256064e-09, 8.0100644e-08, 6.3718843e-08, -2.2748883e-08, 9.5194244e-09, -5.925207e-09, 8.8948423e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.2309, 1.1, 1.7725),  # 1
    (4.2655, 2.36488, None),
    (-14.3608, 1.04, 1.5339),
    (1.8967, 1.14456, None),
    (3.3658, 2.7, 1.6336),  # 5
    (9.4707, 0.35592, None),
    (0.0, 0.3, None),
    (6.5456, 2.65, 1.755),
    (-3.1926, 0.2, None),
    (-4.3364, 0.8, 1.9229),  # 10
    (0.0, 0.15, None),
    (5.6339, 2.55868, 1.5339),
    (-2.3389, 2.0, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.54266, None),  # 15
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
