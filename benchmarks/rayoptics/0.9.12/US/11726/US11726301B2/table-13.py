"""Miniature camera lens, 6 elements, 3.8 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.275786, -0.03012, -0.05064, 0.100984, -0.64169, 2.079722, -5.46804, 9.383538, -9.04894, 3.572005),
    2: (-128.797, -0.07671, 0.095016, -1.64779, 11.31482, -45.0208, 108.6562, -156.36, 122.7601, -40.4083),
    3: (308411.9, -0.0593, 0.201743, -0.77579, 5.833689, -24.0941, 60.25096, -90.4071, 74.63873, -26.0263),
    4: (16.10365, 0.027754, 0.230328, -1.15763, 11.32151, -57.9712, 175.841, -312.77, 302.1114, -121.939),
    5: (0.0, -0.14943, 0.329266, -3.22588, 16.10163, -52.209, 108.9093, -140.519, 101.2685, -30.6638),
    6: (-223.237, -0.21448, 0.547116, -3.00292, 9.628789, -21.5841, 31.36806, -27.7478, 13.02908, -2.20486),
    7: (-16.9935, -0.36296, 0.523631, -1.06775, 2.205786, -5.40201, 9.962776, -11.63, 7.579889, -2.05963),
    8: (0.0, -0.33197, 0.19182, 0.212233, -1.2082, 2.251611, -2.43684, 1.615869, -0.59089, 0.089055),
    9: (0.0, 0.025831, -0.44791, 1.194608, -2.28378, 2.816209, -2.32788, 1.211492, -0.34583, 0.040595),
    10: (-1.44658, 0.091009, -0.25576, 0.580848, -0.78058, 0.572669, -0.23928, 0.057145, -0.00725, 0.000378),
    11: (-12.6817, -0.60506, 0.639085, -0.39897, 0.16435, -0.04521, 0.008203, -0.00094, 6.23e-05, -1.81e-06),
    12: (-11.6076, -0.27909, 0.254791, -0.15675, 0.064452, -0.01813, 0.003458, -0.00043, 3.15e-05, -1.03e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.336561, 0.544296, 1.5441),  # 1
    (7.603372, 0.120526, None),
    (-485.973, 0.313817, 1.6737),
    (5.502457, 0.361361, None),
    (19.58728, 0.22, 1.59294),  # 5
    (19.05897, 0.146213, None),
    (7.714621, 0.22, 1.66917),
    (6.033614, 0.32176, None),
    (16.48896, 0.314722, 1.59572),
    (-3.65652, 0.510038, None),  # 10
    (19.39117, 0.337765, 1.57913),
    (1.38632, 0.163917, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.461456, None),  # 14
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
