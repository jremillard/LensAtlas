"""US11262540B2/embodiment-12: miniature camera lens, 8 elements, 6.3 mm, f/1.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.3 / 1.57
HALF_FIELD = 18.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.045, 1.3, (1.545, 56)),  # 1
    (-9.352, -0.088, None),
    (0.0, 0.133, None),  # 3: stop
    (-10.115, 0.17, (1.669, 19.5)),
    (9.282, 0.101, None),  # 5
    (7.434, 0.368, (1.543, 56.5)),
    (-8.957, 0.219, None),
    (0.0, 0.1, None),
    (-19.874, 0.203, (1.53, 55.8)),
    (2.925, 0.604, None),  # 10
    (5.865, 0.18, (1.584, 28.2)),
    (197.222, 0.07, None),
    (11.135, 0.18, (1.639, 23.5)),
    (2.962, 0.755, None),
    (17.679, 0.17, (1.534, 55.9)),  # 15
    (2.367, 0.126, None),
    (11.718, 0.562, (1.65, 21.5)),
    (-13.705, 0.3, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.258, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.7296, 4.2131e-03, 9.8921e-04, -1.1799e-03, 4.6977e-04, -2.9933e-04, 4.9687e-05, 0.0),
    2: (20.042, -8.0505e-03, 3.8124e-02, -3.1473e-02, 1.2432e-02, -2.4747e-03, 2.0808e-04, 0.0),
    4: (-89.998, -6.4992e-03, 4.4375e-02, -1.0248e-02, -5.4784e-03, 2.6123e-03, -2.6269e-04, 0.0),
    5: (33.917, -9.5777e-04, -1.8482e-02, 9.5767e-02, -6.7034e-02, 1.5874e-02, -9.4331e-04, 0.0),
    6: (23.03, 9.8111e-03, -8.7019e-02, 2.2144e-01, -2.0648e-01, 9.0424e-02, -1.5235e-02, 0.0),
    7: (-12.027, 9.0978e-02, -8.4469e-02, 1.7437e-01, -2.051e-01, 1.1584e-01, -2.3646e-02, 0.0),
    9: (-78.475, 2.7303e-02, 6.7571e-02, -9.4708e-02, 6.0013e-02, -1.2726e-02, 0.0, 0.0),
    10: (-14.772, -4.7118e-02, 5.1557e-02, -7.2384e-02, 3.8975e-02, -8.4857e-03, 0.0, 0.0),
    11: (-41.217, -5.9512e-02, -3.0712e-01, -2.2661e-01, 8.5899e-01, -6.8394e-01, 1.833e-01, 0.0),
    12: (-83.815, 2.0184e-01, -2.3946e-01, -5.9978e-01, 1.2892e+00, -8.905e-01, 2.2466e-01, 0.0),
    13: (-89.975, -8.9618e-02, 4.9576e-01, -1.0636e+00, 1.0479e+00, -5.4003e-01, 1.1892e-01, 0.0),
    14: (-82.8, -2.8612e-02, -1.107e-01, 3.0515e-01, -3.6683e-01, 1.9818e-01, -3.9744e-02, 0.0),
    15: (44.914, -5.1902e-01, 1.7449e-01, 2.4379e-01, -4.8573e-01, 4.5099e-01, -2.2645e-01, 4.583e-02),
    16: (1.0265, -4.967e-01, 3.473e-01, -2.3304e-01, 1.2486e-01, -4.3112e-02, 7.2301e-03, -4.2224e-04),
    17: (25.391, -8.1576e-02, 1.0867e-01, -1.1261e-01, 6.2218e-02, -1.8244e-02, 2.77e-03, -1.7382e-04),
    18: (-82.36, -1.7771e-01, 1.7737e-01, -1.0509e-01, 3.0738e-02, -3.5083e-03, -2.9503e-05, 2.1497e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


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
