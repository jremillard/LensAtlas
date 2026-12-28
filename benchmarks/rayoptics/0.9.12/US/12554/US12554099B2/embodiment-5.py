"""US12554099B2/embodiment-5: miniature camera lens, 11 elements, 8.51 mm, f/1.86. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.51 / 1.86
HALF_FIELD = 44.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.78, None),  # 1: stop
    (3.722, 0.862, (1.544, 56)),
    (15.165, 0.05, None),
    (26.754, 0.248, (1.544, 56)),
    (22.733, 0.066, None),  # 5
    (19.247, 0.4, (1.544, 56)),
    (41.854, 0.03, None),
    (22.26, 0.3, (1.669, 19.5)),
    (8.938, 0.327, None),
    (0.0, 0.389, None),  # 10
    (235.657, 0.32, (1.686, 18.4)),
    (-1171.972, 0.061, None),
    (-18.649, 0.947, (1.534, 55.9)),
    (-7.602, 0.05, None),
    (-7.332, 0.32, (1.584, 28.2)),  # 15
    (-15.532, -0.2, None),
    (0.0, 0.426, None),
    (19.805, 0.43, (1.544, 56)),
    (53.793, 0.737, None),
    (37.052, 0.44, (1.584, 28.2)),  # 20
    (26.855, 0.373, None),
    (3.7, 0.59, (1.544, 56)),
    (7.781, 1.675, None),
    (-11.68, 0.5, (1.534, 55.9)),
    (5.22, 0.5, None),  # 25
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.543, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0, 2.1833e-04, 2.4256e-04, -1.008e-04, 2.7126e-05, -3.377e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -3.0304e-04, 2.86e-06, -3.2064e-05, 5.9801e-05, -7.2766e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (24.449, 1.4913e-03, -1.4783e-04, -1.4521e-04, 1.846e-04, -4.7107e-05, 6.4508e-06, -4.1276e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (83.085, 1.8061e-03, -2.1593e-03, 7.5438e-04, -9.5698e-05, 4.5037e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -7.4608e-04, -2.1207e-03, 9.453e-04, -1.6204e-04, 1.2976e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (72.492, -5.1836e-03, 6.786e-04, 8.6462e-04, -5.9173e-04, 1.6261e-04, -1.8334e-05, 6.1959e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (59.731, -4.4815e-03, 9.5907e-04, 9.0077e-04, -7.5704e-04, 2.3944e-04, -3.2627e-05, 1.6021e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (8.7001, -1.7357e-03, 6.8003e-05, 8.4742e-05, -9.585e-05, 2.6559e-05, -2.103e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (99.0, -9.4131e-03, -2.442e-03, 1.7719e-04, 4.9172e-06, -1.8435e-05, 8.8493e-06, -9.9732e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-99.0, 1.4974e-03, -9.7579e-03, 5.2723e-03, -1.8478e-03, 3.9457e-04, -4.3886e-05, 2.0039e-06, -5.5016e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-85.82, 7.569e-03, -1.1245e-02, 7.8576e-03, -3.065e-03, 7.2023e-04, -1.0169e-04, 7.9353e-06, -2.6326e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 2.2142e-03, -6.974e-03, 3.1381e-03, -1.6415e-04, -2.6569e-04, 9.3865e-05, -1.4574e-05, 1.1292e-06, -3.5928e-08, 0.0, 0.0, 0.0, 0.0),
    15: (-5.039, 6.3695e-03, -3.8044e-03, -1.7376e-03, 2.223e-03, -9.2754e-04, 2.0749e-04, -2.6475e-05, 1.8236e-06, -5.311e-08, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 6.456e-03, -3.1702e-04, -2.7237e-03, 9.5725e-04, 1.4822e-04, -2.3486e-04, 9.6695e-05, -2.3427e-05, 3.7502e-06, -4.0375e-07, 2.8284e-08, -1.1691e-09, 2.1681e-11),
    18: (28.143, 3.4579e-03, -5.2964e-03, 1.4331e-03, -2.6328e-04, 3.2477e-05, -2.8586e-06, 1.9476e-07, -8.8262e-09, 1.7609e-10, 0.0, 0.0, 0.0, 0.0),
    19: (-1.0, 4.7978e-03, -7.4665e-03, 2.5379e-03, -5.448e-04, 7.9779e-05, -8.0608e-06, 5.3929e-07, -2.0997e-08, 3.5104e-10, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 1.5359e-02, -4.446e-03, 2.0795e-04, 8.1946e-05, -2.295e-05, 3.505e-06, -4.1385e-07, 3.8019e-08, -2.3492e-09, 7.8588e-11, -7.4616e-13, -1.4979e-14, 0.0),
    21: (2.6591, -1.4089e-03, 1.8652e-03, -1.2766e-03, 3.1632e-04, -4.4449e-05, 3.7649e-06, -1.8804e-07, 5.0867e-09, -5.7501e-11, 0.0, 0.0, 0.0, 0.0),
    22: (-1.5268, -9.2593e-03, 8.6511e-04, -6.7907e-04, 1.7031e-04, -2.1371e-05, 1.5098e-06, -6.1126e-08, 1.3318e-09, -1.2172e-11, 0.0, 0.0, 0.0, 0.0),
    23: (-5.1137, 9.2772e-03, -3.9283e-03, 3.4813e-04, 1.0638e-05, -4.5192e-06, 3.7994e-07, -1.5528e-08, 3.2025e-10, -2.6695e-12, 0.0, 0.0, 0.0, 0.0),
    24: (-0.16837, -1.6576e-02, 5.7829e-04, 6.0051e-05, -5.093e-06, 1.2908e-07, 4.5394e-10, -8.7753e-11, 1.683e-12, -1.0737e-14, 0.0, 0.0, 0.0, 0.0),
    25: (-1.2841, -1.772e-02, 1.5979e-03, -1.0439e-04, 5.6649e-06, -2.7145e-07, 9.9666e-09, -2.3707e-10, 3.1219e-12, -1.7019e-14, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 11,
    6: 13,
    7: 15,
    8: 18,
    9: 20,
    10: 22,
    11: 24,
}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
