"""Miniature camera lens, 4 elements, 0.92 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.046  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.11505789, -0.01451125, -0.00097452063, 3.0748389e-05, 4.6081578e-05, 1.4105679e-05, 1.071997e-07, -8.9448001e-07, -3.1468219e-07, -7.8531627e-08, 3.897273e-09, 8.0598589e-09, 2.662368e-09, 1.056944e-09, -8.1427107e-11, -1.0000295e-10, -2.6007954e-11, 6.9954425e-12),
    4: (-1.0, 0.084767719, 0.022090459, -0.052183715, 0.025112141, 0.015819636, 0.0034396162, -0.00094712809, -0.0013865917, -0.00086785576, -0.00040085574, -0.00012273161, -2.6170948e-06, 1.9941785e-05, 2.9096871e-05, 1.8418103e-05, 6.6543843e-06, -1.9192956e-06, -2.7457388e-06),
    5: (-1.0, 0.017141693, -0.042398354, 0.057699321, -0.0015364979, -0.0027507788, -0.00069125294, -0.00083728172, -0.00026920618, 0.00044826388, 0.00017512845, 3.1125296e-05, -1.4630616e-05, -2.1805924e-05, -1.7264162e-05, -1.3312986e-05, -1.204279e-05, -4.5335502e-07, 4.7778598e-06),
    6: (-1.0, -0.020040339, 0.19516244, -0.26039368, 0.011993868, 0.15762977, 0.071955178, -0.14658578, -0.28139278, -0.28556196, -0.098724477, 0.35340907, 0.94184553, 0.90811093, 1.3993434, -1.8814458, -2.2201577, -5.6756273, 7.2118691),
    8: (-1.0, -0.013205174, -0.15901156, -0.89946096, 4.2675448, -4.3477198, -6.9433009, -0.46934431, 29.579974, 34.89688, -50.104688, -114.33278, -70.980959, 68.957894, 228.97593, 622.24622, 169.5775, -2481.1476, 1536.0345),
    9: (-1.0, 0.0028503971, -0.045749659, 0.0037431865, -0.013917689, 0.044637734, 0.011883763, -0.027874913, -0.033350745, -0.01852382, 0.0040759848, 0.018035561, 0.018140838, 0.010176298, -0.00077865541, -0.0092731207, -0.01053643, -0.0062486228, 0.0095654637),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.7262, 1.25, 1.7725),  # 1
    (4.5792, 2.6384, None),
    (-2.0, 1.171, 1.53391),
    (2.65, 0.539, None),
    (1.68, 2.4851, 1.65181),  # 5
    (39.3358, 0.2162, None),
    (0.0, 0.2039, None),
    (-8.8174, 1.7414, 1.53391),
    (-0.973, 1.0, None),
    (0.0, 0.545, 1.5168),  # 10
    (0.0, 0.72, None),  # 11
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
