"""US11262540B2/embodiment-9: miniature camera lens, 8 elements, 6.15 mm, f/1.59. RayOptics 0.9.12.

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
EPD = 6.15 / 1.59
HALF_FIELD = 18.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.173, None),  # 1: stop
    (1.935, 1.47, (1.545, 56)),
    (-10.786, 0.04, None),
    (87.418, 0.17, (1.614, 26)),
    (2.718, 0.26, None),  # 5
    (2.532, 0.16, (1.582, 30.2)),
    (2.504, 0.45, None),
    (0.0, -0.4, None),
    (2.371, 0.514, (1.53, 55.8)),
    (2.16, 0.621, None),  # 10
    (8.576, 0.18, (1.584, 28.2)),
    (-8.459, 0.049, None),
    (45.591, 0.17, (1.614, 26)),
    (3.395, 0.568, None),
    (5.412, 0.175, (1.582, 30.2)),  # 15
    (1.927, 0.168, None),
    (12.327, 0.606, (1.669, 19.5)),
    (-17.395, 0.3, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.253, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.4586, 2.3046e-03, 5.5485e-03, -5.3536e-03, 3.0692e-03, -8.6766e-04, 8.6524e-05, 0.0, 0.0),
    3: (28.791, -7.5505e-02, 1.0539e-01, -6.2893e-02, 2.1028e-02, -3.7284e-03, 2.7703e-04, 0.0, 0.0),
    4: (-89.603, -1.0641e-01, 1.3737e-01, -7.7905e-02, 2.5447e-02, -3.9228e-03, 1.7136e-04, 0.0, 0.0),
    5: (-7.8897, -3.6631e-03, 1.1723e-01, -1.594e-01, 1.3071e-01, -5.3401e-02, 9.5932e-03, 0.0, 0.0),
    6: (-19.952, 3.6026e-03, 7.9698e-02, -1.5189e-01, 1.2113e-01, -4.7559e-02, 8.8955e-03, 0.0, 0.0),
    7: (-21.118, 7.0356e-02, -2.2493e-01, 5.1587e-01, -5.092e-01, 2.3455e-01, -3.9828e-02, 0.0, 0.0),
    9: (0.44541, 2.6219e-02, -2.9684e-01, 6.9634e-01, -6.7324e-01, 3.1218e-01, -5.6932e-02, 0.0, 0.0),
    10: (-2.3276, -2.403e-02, -7.7358e-02, 1.1534e-01, -8.4656e-02, 1.9508e-02, 0.0, 0.0, 0.0),
    11: (-23.063, -1.475e-02, -3.7102e-01, 3.2261e-01, -3.5928e-01, 2.9734e-01, -8.3881e-02, 0.0, 0.0),
    12: (22.304, 1.5878e-01, -3.413e-01, 1.5569e-01, 1.6088e-02, -3.8652e-03, 0.0, 0.0, 0.0),
    13: (-90.0, -9.8609e-02, 2.2516e-01, -3.1129e-01, 2.4974e-01, -1.1711e-01, 2.2259e-02, 0.0, 0.0),
    14: (-82.8, -5.1954e-02, -1.9037e-02, 6.447e-02, -4.9426e-02, 1.6523e-02, -2.3234e-03, 0.0, 0.0),
    15: (11.89, -2.9706e-01, -1.3862e-01, 3.6718e-01, -3.106e-01, 1.2481e-01, -1.9124e-02, 1.1144e-04, 0.0),
    16: (-1.0104, -2.9732e-01, 1.1044e-01, 2.5399e-02, -9.1938e-02, 6.0875e-02, -1.7009e-02, 1.7502e-03, 0.0),
    17: (34.255, -1.5346e-01, 2.7e-01, -2.8846e-01, 1.6347e-01, -4.9494e-02, 7.5349e-03, -4.038e-04, -1.1557e-05),
    18: (-82.36, -2.0739e-01, 1.6211e-01, -8.8193e-02, 3.0802e-02, -6.1821e-03, 7.1398e-04, -4.3935e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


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
