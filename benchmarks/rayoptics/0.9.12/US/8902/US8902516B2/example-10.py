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
    3: (-1.0, 0.039948848, -0.0011137545, -0.0013309814, -0.00030038892, -3.44023e-05, 2.5420387e-06, 2.7105504e-06, 9.6119859e-07, 2.2817587e-07, 3.2265177e-08, -4.0826797e-09, -4.0363851e-09, -1.5135919e-09, -3.3362723e-10, -1.7843927e-11, 3.5471944e-11, 6.9344125e-12, -1.1680562e-12),
    4: (-1.0, 0.08178493, -0.030331822, 0.022741218, 0.0096428532, 0.00022291919, -0.0012383655, -0.00073389469, -0.00029319958, -8.3764309e-05, -1.0485898e-05, 6.873694e-06, 6.7251867e-06, 3.4494035e-06, 1.1912463e-06, 1.514409e-07, -1.2696575e-07, -9.8807547e-08, 1.3386159e-08),
    5: (-1.0, 0.00077132831, 0.01987851, 0.0026597867, 0.0019123889, 0.00057289704, -0.00030423713, -0.00025078518, -3.3824921e-05, 4.582415e-05, 2.9933653e-05, 7.3725445e-06, -2.2717191e-06, -3.3959598e-06, -1.8878295e-06, -4.1076326e-07, 1.8133649e-07, 2.2789366e-07, -4.7895393e-08),
    6: (-1.0, -0.0007924534, 0.019903167, 0.0061410514, -0.015761885, 0.015345355, 0.019908451, -0.0027725467, -0.020931303, -0.016938937, 0.014767616, -0.016299221, 0.084765081, -0.073983858, -0.034508226, 0.12025566, -0.11095032, 0.040600006, -0.0025151177),
    12: (-1.0, 0.0030766875, -0.0081211176, 0.00039751876, 0.00049032983, 0.00012104778, 1.70595e-05, 9.8949984e-07, -3.5960001e-07, -3.3942046e-07, -2.2830939e-07, -1.5848224e-07, -6.7176761e-08, -1.4405761e-08, 5.218187e-09, 8.3745456e-09, 3.9281284e-09, -4.8761656e-10, -5.8298476e-10),
    13: (-1.0, -0.0031515149, 0.015067387, -0.0016268569, -0.00076255645, 6.9465913e-06, 8.9932412e-05, 3.311259e-05, 6.2735765e-06, -1.3294587e-06, -1.2770921e-06, -4.2691728e-07, -9.6230802e-09, 8.6283748e-08, 6.558393e-08, -2.3092798e-08, 9.5595448e-09, -6.0074431e-09, 8.2532367e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.5803, 1.1, 1.755),  # 1
    (4.2212, 2.2938, None),
    (-12.451, 1.04, 1.5339),
    (1.9709, 1.13366, None),
    (3.1309, 2.55984, 1.614),  # 5
    (11.2086, 0.36032, None),
    (0.0, 0.3, None),
    (6.6118, 2.65028, 1.7725),
    (-3.0702, 0.2, None),
    (-3.7319, 0.8, 1.9229),  # 10
    (0.0, 0.15, None),
    (5.9238, 2.18027, 1.5339),
    (-2.2424, 0.15, None),
    (0.0, 0.6, 1.5168),
    (0.0, 2.1955, None),  # 15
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
