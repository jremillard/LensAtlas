"""Miniature camera lens, 5 elements, 7.48 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.4255918, -0.05161357, 0.2247567, -0.5050674, 0.7088223, -0.6361469, 0.3657566, -0.1303554, 0.02623078, -0.002280302),
    3: (-4.189796, -0.09581518, 0.5544263, -1.349428, 1.981171, -1.860411, 1.122967, -0.4216575, 0.08966483, -0.008256129),
    4: (73.70952, -0.1215112, 0.7736961, -2.282561, 4.098076, -4.705855, 3.46821, -1.586002, 0.409444, -0.04561613),
    5: (-23.77102, -0.1434538, 3.64106, -22.33903, 81.17894, -185.4261, 269.139, -240.5989, 120.7425, -26.00819),
    6: (-69.44437, 0.1547358, 0.06471689, -1.15615, 5.375622, -13.32243, 19.53774, -16.96572, 8.086216, -1.633928),
    7: (38.84352, 0.27495, -0.7552064, 3.564938, -10.67174, 20.05549, -23.74388, 17.11546, -6.80244, 1.134549),
    8: (-27.24188, -0.02980432, 0.05972023, -0.211338, 0.3459293, -0.3092579, 0.1579299, -0.04613481, 0.007216404, -0.0004708373),
    9: (-1.877642, 0.1050089, -0.1337822, -0.06761692, 0.253949, -0.2254581, 0.1008695, -0.02507138, 0.003335966, -0.0001874358),
    10: (-2.372566, 0.1279851, -0.2885315, 0.2643489, -0.1168955, 0.02236758, 0.001098722, -0.001346818, 0.0002403235, -1.495536e-05),
    11: (3.85393, -0.009776447, -0.06944403, 0.1639667, -0.1709064, 0.1011728, -0.03571004, 0.007434219, -0.0008441254, 4.044499e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.72, None),  # 1
    (1.7842, 1.1109, 1.544),
    (-12.2559, 0.1745, None),
    (12.8677, 0.5415, 1.671),
    (2.4545, 0.4471, None),  # 5
    (-6.5598, 0.3018, 1.544),
    (8.3901, 1.9894, None),
    (-4.6363, 0.5577, 1.671),
    (-2.1388, 0.0502, None),
    (-1.9143, 0.39, 1.544),  # 10
    (-4.7363, 0.1, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.6263, None),  # 13
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
