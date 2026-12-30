"""Miniature camera lens, 4 elements, 0.86 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.043  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.10609687, -0.014410552, -0.00082832053, 7.0213835e-05, 5.3995669e-05, 1.5155698e-05, 6.6987875e-08, -9.8312884e-07, -3.5385093e-07, -9.0652028e-08, 9.9153588e-10, 7.551612e-09, 2.6342395e-09, 1.0824083e-09, -6.9830011e-11, -9.5540478e-11, -2.4888725e-11, 7.0997614e-12),
    4: (-1.0, 0.10158327, 0.041240748, -0.058904203, 0.022537482, 0.015569863, 0.0036761736, -0.00075881504, -0.001306595, -0.00085294701, -0.0004086961, -0.00013445777, -1.1284516e-05, 1.5006498e-05, 2.6972696e-05, 1.7846476e-05, 6.9251316e-06, -1.393341e-06, -2.1769423e-06),
    5: (-1.0, 0.042162078, -0.046860753, 0.062807764, -0.00063129083, -0.0033383056, -0.0012507644, -0.001101116, -0.00031822305, 0.00050304668, 0.00024368567, 7.8153418e-05, 1.3949125e-05, -7.8394063e-06, -1.2168055e-05, -1.2552747e-05, -1.2849256e-05, -1.4681535e-06, 4.0383916e-06),
    6: (-1.0, -0.038218925, 0.28537551, -0.28537203, -0.062805221, 0.16397446, 0.2056693, 0.063625673, -0.11684107, -0.30448598, -0.39783731, -0.24702817, 0.2717189, 0.27274883, 1.4407377, -0.43857964, 0.79595952, -3.126976, 1.5520007),
    8: (-1.0, -0.057712815, -0.10765391, -0.7487428, 4.3118496, -4.5777361, -7.4881332, -1.1345463, 29.267811, 35.866851, -46.726185, -107.6628, -61.778481, 75.616722, 219.27111, 572.97633, 61.766356, -2587.5138, 1873.3968),
    9: (-1.0, -0.0075748002, -0.014158027, 0.0091661541, -0.02156984, 0.036163245, 0.0073264262, -0.028145923, -0.030895673, -0.015153357, 0.0070157554, 0.019832757, 0.018655709, 0.0096324716, -0.0019218368, -0.010509032, -0.011376745, -0.0062928483, 0.010611408),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.0021, 1.25, 1.7725),  # 1
    (4.4761, 2.7914, None),
    (-2.1, 1.1501, 1.53391),
    (2.7174, 0.549, None),
    (1.6402, 2.4485, 1.6336),  # 5
    (29.2099, 0.3225, None),
    (0.0, 0.2039, None),
    (-30.2143, 1.7942, 1.53391),
    (-0.9274, 1.0, None),
    (0.0, 0.545, 1.5168),  # 10
    (0.0, 0.4625, None),  # 11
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
print(json.dumps(out))
