"""US12554099B2/embodiment-9: miniature camera lens, 11 elements, 7.05 mm, f/1.79. RayOptics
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
STOP = 5
EPD = 7.05 / 1.79
HALF_FIELD = 40.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.722, 1.146, (1.545, 56.1)),  # 1
    (21.545, 0.037, None),
    (9.362, 0.293, (1.686, 18.4)),
    (6.349, 0.256, None),
    (0.0, 0.218, None),  # 5: stop
    (35.453, 0.28, (1.686, 18.4)),
    (20.71, 0.113, None),
    (19.251, 0.51, (1.544, 56)),
    (-21.381, 0.041, None),
    (-19.354, 0.28, (1.634, 23.8)),  # 10
    (94.377, 0.11, None),
    (-163.283, 0.422, (1.544, 56)),
    (-22.743, 0.05, None),
    (-22.211, 0.505, (1.544, 56)),
    (-17.073, 0.3, None),  # 15
    (43.192, 0.455, (1.634, 23.8)),
    (20.362, 0.104, None),
    (6.041, 0.74, (1.562, 44.6)),
    (-21.118, 0.434, None),
    (6.919, 0.6, (1.566, 37.4)),  # 20
    (4.281, 0.856, None),
    (-11.956, 0.7, (1.534, 56)),
    (5.929, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.271, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (-0.9403, 3.7812e-03, -2.3569e-03, 1.7707e-03, -7.2121e-04, 1.643e-04, -1.979e-05, 9.5735e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-99.0, 3.6882e-02, -3.7305e-02, 1.8992e-02, -5.712e-03, 1.0213e-03, -1.0117e-04, 4.3317e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-4.8377, 3.9241e-02, -3.7892e-02, 1.6854e-02, -3.9813e-03, 4.1458e-04, 6.5715e-06, -3.3856e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.51437, 1.2358e-02, -1.2987e-02, 5.0872e-03, -1.2545e-03, 1.8302e-04, -9.4261e-06, -1.0429e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-99.0, -5.7781e-03, -4.4563e-03, -2.8888e-03, 4.3003e-03, -1.9548e-03, 4.303e-04, -4.0254e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (50.0, -5.5174e-04, -4.9659e-03, -7.3923e-03, 7.6037e-03, -2.648e-03, 4.267e-04, -2.8019e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-41.568, 8.7335e-03, -1.2475e-03, -9.2864e-03, 6.1038e-03, -1.5763e-03, 1.8206e-04, -7.8875e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (59.952, 1.4548e-02, -1.2018e-02, 3.3687e-03, -1.3252e-03, 5.9651e-04, -1.302e-04, 1.0193e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.46099, 2.1948e-02, -2.938e-02, 1.5621e-02, -4.4e-03, 6.5621e-04, -4.5864e-05, 1.0525e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 1.6499e-02, -1.8701e-02, 5.7316e-03, 5.2023e-04, -8.2554e-04, 2.2432e-04, -2.6452e-05, 1.1893e-06, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 2.0356e-03, -5.0185e-03, 1.5289e-03, -6.9813e-04, 2.6136e-04, -4.5651e-05, 3.464e-06, -8.3521e-08, 0.0, 0.0, 0.0, 0.0),
    13: (49.386, -6.3962e-03, 6.8868e-03, -5.1383e-03, 1.972e-03, -4.1406e-04, 4.4273e-05, -1.8643e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (49.078, -4.5918e-03, 1.3913e-02, -1.2649e-02, 5.1911e-03, -1.0953e-03, 1.1614e-04, -4.9246e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -7.3015e-03, -6.4204e-03, 9.5285e-03, -7.0194e-03, 2.6952e-03, -5.798e-04, 7.0919e-05, -4.6025e-06, 1.227e-07, 0.0, 0.0, 0.0),
    16: (0.0, -1.4633e-03, -1.7361e-02, 1.4281e-02, -6.3201e-03, 1.5534e-03, -2.141e-04, 1.5254e-05, -4.2652e-07, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 2.6229e-02, -5.5722e-02, 3.6293e-02, -1.3889e-02, 3.3514e-03, -5.1783e-04, 4.9749e-05, -2.704e-06, 6.3523e-08, 0.0, 0.0, 0.0),
    18: (-1.7751, 1.8071e-02, -2.0525e-02, 8.679e-03, -2.5046e-03, 5.6568e-04, -1.0661e-04, 1.5343e-05, -1.4685e-06, 8.0052e-08, -1.8481e-09, 0.0, 0.0),
    19: (0.0, -1.067e-02, 2.8981e-02, -2.0257e-02, 7.533e-03, -1.7344e-03, 2.5717e-04, -2.4565e-05, 1.4566e-06, -4.8565e-08, 6.92e-10, 0.0, 0.0),
    20: (-0.24102, -4.0558e-02, 2.0041e-02, -1.0606e-02, 3.2392e-03, -6.1745e-04, 7.598e-05, -5.9841e-06, 2.8977e-07, -7.8354e-09, 9.0433e-11, 0.0, 0.0),
    21: (-1.3202, -1.9257e-02, 3.9347e-03, -1.8997e-03, 5.7394e-04, -1.0583e-04, 1.2712e-05, -1.0308e-06, 5.6413e-08, -1.9981e-09, 4.1201e-11, -3.7364e-13, 0.0),
    22: (-1.9198, -9.2068e-03, -2.0319e-03, 3.3386e-04, 1.4167e-04, -4.6783e-05, 6.1955e-06, -4.6314e-07, 2.1094e-08, -5.8246e-10, 8.9914e-12, -5.9676e-14, 0.0),
    23: (0.0, -1.3751e-02, -1.9436e-04, 2.179e-04, -3.8753e-05, 5.1963e-06, -5.1364e-07, 3.4938e-08, -1.6009e-09, 4.8639e-11, -9.4209e-13, 1.0563e-14, -5.2329e-17),
}  # fmt: skip

ELEMENTS = {
    1: 1,
    2: 3,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 16,
    9: 18,
    10: 20,
    11: 22,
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
