"""US12164179B2/embodiment-3: miniature camera lens, 7 elements, 6.691 mm, f/1.85. RayOptics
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
EPD = 6.691 / 1.85
HALF_FIELD = 42.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.706, None),  # 1: stop
    (2.576, 0.991, (1.5346, 55.69)),
    (13.862, 0.1, None),
    (12.597, 0.31, (1.67, 19.39)),
    (6.024, 0.515, None),  # 5
    (-14.847, 0.596, (1.5346, 55.69)),
    (-17.473, 0.03, None),
    (49.658, 0.4, (1.67, 19.39)),
    (-71.197, 0.739, None),
    (-18.049, 0.422, (1.5661, 37.71)),  # 10
    (-23.833, 0.311, None),
    (3.5, 0.769, (1.5438, 56.03)),
    (6.708, 0.973, None),
    (-6.256, 0.62, (1.5438, 56.03)),
    (6.256, 0.335, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.479, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.16281, -9.3038e-04, 9.9594e-04, -1.2805e-03, 7.6333e-04, -1.5116e-04, -8.6463e-05, 5.8214e-05, -1.3674e-05, 1.1333e-06),
    3: (0.0, -8.4614e-03, 2.1311e-03, 1.9639e-03, -8.0226e-04, -1.3975e-03, 1.4462e-03, -5.8877e-04, 1.158e-04, -9.13e-06),
    4: (0.0, -1.2264e-02, 7.2687e-03, 2.1956e-03, -4.2776e-03, 2.693e-03, -1.0498e-03, 3.1537e-04, -6.3014e-05, 5.7713e-06),
    5: (0.0, 8.9061e-03, -4.9648e-02, 1.4563e-01, -2.3104e-01, 2.2947e-01, -1.4459e-01, 5.614e-02, -1.2236e-02, 1.1468e-03),
    6: (0.0, -3.5914e-03, -5.6947e-02, 1.6757e-01, -2.8727e-01, 2.9806e-01, -1.9169e-01, 7.4643e-02, -1.6121e-02, 1.4835e-03),
    7: (0.0, -1.6444e-01, 3.06e-01, -4.4152e-01, 4.46e-01, -3.0596e-01, 1.3776e-01, -3.8989e-02, 6.3079e-03, -4.461e-04),
    8: (0.0, -1.4799e-01, 2.4501e-01, -3.5023e-01, 3.5371e-01, -2.4256e-01, 1.091e-01, -3.0891e-02, 5.0106e-03, -3.5521e-04),
    9: (0.0, -2.77e-02, 1.3599e-02, -2.2908e-02, 2.4276e-02, -1.598e-02, 6.4868e-03, -1.5939e-03, 2.1853e-04, -1.2729e-05),
    10: (0.0, 8.1379e-03, -1.0498e-02, 5.0116e-03, -2.8195e-03, 1.2956e-03, -4.2474e-04, 8.7727e-05, -1.022e-05, 5.1027e-07),
    11: (0.0, -1.6698e-02, -2.8423e-03, 3.9526e-03, -1.8096e-03, 4.9207e-04, -8.0937e-05, 7.8203e-06, -4.0747e-07, 8.7946e-09),
    12: (-0.67859, -2.4958e-02, -6.0206e-03, 2.3808e-03, -4.7525e-04, 6.3198e-05, -5.3407e-06, 2.7092e-07, -7.5121e-09, 8.7592e-11),
    13: (0.0, 1.3916e-02, -1.6196e-02, 4.6868e-03, -8.4349e-04, 1.0009e-04, -7.7027e-06, 3.6719e-07, -9.7898e-09, 1.1107e-10),
    14: (0.0, -1.8593e-02, -1.9452e-03, 1.3387e-03, -2.0886e-04, 1.743e-05, -8.8073e-07, 2.7093e-08, -4.6909e-10, 3.5154e-12),
    15: (0.0, -2.582e-02, 1.488e-03, 7.448e-05, -1.7695e-05, 1.3719e-06, -7.1143e-08, 2.677e-09, -6.1032e-11, 5.91e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
