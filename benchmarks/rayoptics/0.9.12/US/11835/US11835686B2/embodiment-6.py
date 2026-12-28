"""US11835686B2/embodiment-6: miniature camera lens, 8 elements, 5.33 mm, f/1.4. RayOptics 0.9.12.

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
EPD = 5.33 / 1.4
HALF_FIELD = 39.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.7075, None),  # 1: stop
    (3.144, 0.8876, (1.546, 56.11)),
    (-42.7606, 0.03, None),
    (2.2608, 0.258, (1.678, 19.25)),
    (1.6158, 0.7683, None),  # 5
    (61.8597, 0.5416, (1.546, 56.11)),
    (32.7094, 0.1011, None),
    (7.047, 0.5963, (1.546, 56.11)),
    (-15.3811, 0.4364, None),
    (-1.1153, 0.24, (1.678, 19.25)),  # 10
    (-1.3726, 0.03, None),
    (6.5915, 0.5635, (1.559, 44.69)),
    (2.7061, 0.03, None),
    (1.645, 0.5014, (1.546, 56.11)),
    (-885.8726, 0.6788, None),  # 15
    (-6.494, 0.45, (1.546, 56.11)),
    (4.0537, 0.141, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.84, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, 4.6578e-03, 1.8577e-04, -1.3298e-03, 1.3463e-03, -5.8185e-04, 1.3191e-04, -1.5878e-05, 1.5294e-06, -1.7363e-07),
    3: (0.0, 2.8802e-02, -1.8963e-02, 1.1675e-02, -5.2098e-03, 1.4959e-03, -2.4364e-04, 1.6427e-05, 0.0, 0.0),
    4: (0.0583, -6.566e-02, 3.2759e-02, -3.5601e-02, 3.0733e-02, -1.8313e-02, 6.7579e-03, -1.3884e-03, 1.2145e-04, 0.0),
    5: (-0.0693, -1.0901e-01, 5.7811e-02, -5.8732e-02, 4.4648e-02, -2.4785e-02, 8.6897e-03, -1.8128e-03, 2.0945e-04, -1.5557e-05),
    6: (0.0, -1.7584e-02, 1.0971e-02, -3.3281e-02, 5.2362e-02, -5.4936e-02, 3.6309e-02, -1.4654e-02, 3.2953e-03, -3.1661e-04),
    7: (0.0, -7.8055e-02, 2.3119e-02, -5.1378e-02, 8.0154e-02, -7.2305e-02, 3.9657e-02, -1.307e-02, 2.3741e-03, -1.8214e-04),
    8: (3.6351, -7.7149e-02, 2.683e-02, -9.0401e-02, 1.368e-01, -1.1746e-01, 6.2138e-02, -1.9878e-02, 3.4947e-03, -2.5683e-04),
    9: (0.0, -1.084e-02, -6.6365e-03, -3.0636e-02, 3.958e-02, -2.3164e-02, 7.2702e-03, -1.18e-03, 7.5296e-05, 6.4218e-07),
    10: (-0.9959, 2.556e-01, -2.4926e-01, 1.6906e-01, -6.3499e-02, 8.1345e-03, 2.8388e-03, -1.3275e-03, 2.0679e-04, -1.1813e-05),
    11: (-1.0292, 2.053e-01, -2.0253e-01, 1.4284e-01, -6.6188e-02, 2.0002e-02, -3.7834e-03, 4.1031e-04, -2.0038e-05, 8.5086e-08),
    12: (-3.6539, -4.311e-02, 4.7947e-02, -3.9897e-02, 1.9911e-02, -6.8324e-03, 1.594e-03, -2.3869e-04, 2.057e-05, -7.6956e-07),
    13: (-0.1176, -3.1949e-01, 2.621e-01, -1.574e-01, 6.3215e-02, -1.7016e-02, 3.0157e-03, -3.3446e-04, 2.0899e-05, -5.5978e-07),
    14: (-0.99, -1.4147e-01, 1.0968e-01, -8.2549e-02, 3.3244e-02, -7.8003e-03, 1.1204e-03, -9.7298e-05, 4.6941e-06, -9.6625e-08),
    15: (5.0, 1.7795e-01, -1.2372e-01, 3.4203e-02, -4.4872e-03, 2.3789e-04, -7.2682e-07, 4.4279e-07, -1.0871e-07, 4.5691e-09),
    16: (1.5447, -1.4613e-02, -4.0791e-02, 2.6169e-02, -6.7793e-03, 9.7613e-04, -8.5154e-05, 4.5132e-06, -1.3454e-07, 1.7338e-09),
    17: (0.0, -4.8157e-02, -9.9788e-03, 1.0362e-02, -3.1064e-03, 5.0181e-04, -4.8261e-05, 2.7613e-06, -8.6827e-08, 1.1554e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
