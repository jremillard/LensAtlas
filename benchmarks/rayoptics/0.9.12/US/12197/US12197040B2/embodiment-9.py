"""US12197040B2/embodiment-9: miniature camera lens, 8 elements, 6.93 mm, f/1.78. RayOptics 0.9.12.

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
EPD = 6.93 / 1.78
HALF_FIELD = 38.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.83, None),  # 1: stop
    (2.6521, 1.136, (1.545, 56.1)),
    (13.6249, 0.196, None),
    (12.3705, 0.383, (1.715, 15)),
    (5.4202, 0.53, None),  # 5
    (58.6885, 0.379, (1.671, 37.7)),
    (22.6578, 0.142, None),
    (32.9628, 0.792, (1.544, 56)),
    (-20.6356, -0.279, None),
    (0.0, 0.866, None),  # 10
    (7.6814, 0.554, (1.56, 47.6)),
    (36.3689, 0.43, None),
    (182.8154, 0.622, (1.634, 23.8)),
    (-16.5527, 0.307, None),
    (-20.6979, 0.427, (1.577, 41.9)),  # 15
    (4.0568, 0.164, None),
    (3.5128, 0.541, (1.53, 55.8)),
    (3.2587, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.377, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.832662, 5.71907e-03, 8.43107e-04, -3.00067e-04, 2.4819e-04, -1.02328e-04, 2.25147e-05, -2.27562e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-66.3456, -5.49545e-03, 2.95509e-03, -7.1632e-04, 2.27912e-05, 1.83167e-05, -3.0052e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (20.2927, -1.5247e-02, 7.73578e-03, -4.51547e-04, -1.19015e-03, 6.89033e-04, -1.59223e-04, 1.47673e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (5.29305, -9.81959e-03, 6.6233e-03, 2.19339e-04, -2.02291e-03, 1.387e-03, -4.30286e-04, 5.95842e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (91.2304, -2.53816e-02, 5.30962e-03, -9.80533e-03, 7.08388e-03, -3.35279e-03, 9.23881e-04, -1.0116e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (28.8341, -3.35698e-02, 1.7541e-02, -1.92001e-02, 1.24535e-02, -5.51842e-03, 1.64477e-03, -2.69626e-04, 1.79861e-05, 0.0, 0.0, 0.0, 0.0),
    8: (98.9858, -2.74158e-02, 2.02003e-02, -1.63241e-02, 9.63588e-03, -4.41696e-03, 1.50951e-03, -3.30154e-04, 3.98276e-05, -2.00345e-06, 0.0, 0.0, 0.0),
    9: (75.2272, -2.70329e-02, 1.08435e-02, -7.35165e-03, 4.41754e-03, -1.86005e-03, 5.02161e-04, -8.27867e-05, 7.53475e-06, -2.77095e-07, 0.0, 0.0, 0.0),
    11: (-51.7269, -1.19824e-02, 1.00702e-02, -1.39871e-02, 8.36689e-03, -3.20885e-03, 7.93824e-04, -1.20959e-04, 1.0178e-05, -3.56221e-07, 0.0, 0.0, 0.0),
    12: (-14.8435, -1.56568e-02, 2.12515e-02, -2.01797e-02, 9.95499e-03, -3.18048e-03, 6.76753e-04, -9.3594e-05, 8.02647e-06, -3.86868e-07, 8.00406e-09, 0.0, 0.0),
    13: (-73.4709, -1.30744e-02, 1.3145e-02, -1.12417e-02, 4.93364e-03, -1.32202e-03, 2.22504e-04, -2.34218e-05, 1.49698e-06, -5.32335e-08, 8.0971e-10, 0.0, 0.0),
    14: (-99.0, -6.7318e-03, -1.3735e-03, -1.47731e-03, 1.3291e-03, -4.27552e-04, 7.32164e-05, -7.33227e-06, 4.32414e-07, -1.39622e-08, 1.9088e-10, 0.0, 0.0),
    15: (18.4654, -4.2234e-02, 8.2146e-03, -1.28375e-03, 2.50625e-04, -4.11764e-05, 4.99966e-06, -4.54424e-07, 3.00157e-08, -1.32781e-09, 3.44708e-11, -3.92899e-13, 0.0),
    16: (-38.1804, -1.33512e-02, 4.71816e-03, -2.65824e-04, -2.89454e-04, 8.91357e-05, -1.26774e-05, 1.05538e-06, -5.4228e-08, 1.69527e-09, -2.95993e-11, 2.21486e-13, 0.0),
    17: (-45.8522, 1.82512e-02, -2.5538e-02, 1.2688e-02, -3.50219e-03, 6.02081e-04, -6.81562e-05, 5.21761e-06, -2.71758e-07, 9.48975e-09, -2.12624e-10, 2.76273e-12, -1.58288e-14),
    18: (-0.718374, -2.68792e-02, -3.80566e-03, 2.9252e-03, -7.51736e-04, 1.14925e-04, -1.16101e-05, 8.03265e-07, -3.83695e-08, 1.24749e-09, -2.64174e-11, 3.29124e-13, -1.83236e-15),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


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
