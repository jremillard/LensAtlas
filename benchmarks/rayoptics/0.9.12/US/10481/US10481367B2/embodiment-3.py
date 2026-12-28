"""US10481367B2/embodiment-3: miniature camera lens, 7 elements, 3.89 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 3.89 / 2.3
HALF_FIELD = 38.355

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (49.801, 0.2, (1.8052, 25.46)),
    (18.676, 0.102, None),
    (3.117, 0.5, (1.5445, 55.99)),
    (-11.257, 0.03, None),  # 5
    (3.876, 0.289, (1.8052, 25.46)),
    (3.247, 0.388, None),
    (16.638, 0.518, (1.6713, 19.24)),
    (4.52, 0.321, None),
    (-14.764, 1.049, (1.5352, 56.12)),  # 10
    (-1.175, 0.02, None),
    (12.924, 0.589, (1.5352, 56.12)),
    (3.458, 0.25, None),
    (5.9368, 0.563, (1.5352, 56.12)),
    (1.5441, 0.8, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.213, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2409.9, -8.0774e-03, -1.4764e-02, 7.7933e-03, 1.3383e-02, -6.0726e-04, -8.9396e-03, 0.0),
    3: (151.62, -7.1356e-03, 2.8798e-03, 8.4016e-03, 1.5917e-02, 1.6351e-02, -2.1575e-02, 0.0),
    4: (-4.1435, -6.7207e-03, -4.857e-03, -4.1828e-04, 8.4168e-03, 9.2036e-03, -1.1508e-02, 0.0),
    5: (84.792, -6.8042e-02, 5.6237e-03, -8.6076e-03, 1.4449e-03, 7.5493e-04, -6.3651e-03, 2.2147e-03),
    6: (0.0, -3.5413e-03, 1.2367e-03, 4.1613e-03, -8.1635e-03, -3.0015e-03, -7.9213e-04, -9.8633e-04),
    7: (0.0, -4.6286e-03, 7.4097e-03, -1.3554e-03, -3.0499e-03, -4.7524e-03, -8.4909e-04, -3.2385e-04),
    8: (-505.75, -1.1221e-01, -1.357e-02, -7.7661e-03, 1.0602e-02, 7.0457e-03, 2.2778e-04, -2.682e-03),
    9: (8.4352, -7.7391e-02, -5.155e-03, -6.7818e-04, -9.4333e-04, 2.7661e-04, 0.0, 0.0),
    10: (57.858, -5.0075e-03, 1.4054e-02, -9.0754e-03, -1.3973e-04, 4.6024e-04, 0.0, 0.0),
    11: (-2.7431, -6.8035e-02, 2.0665e-02, -2.1596e-03, 4.8355e-04, 0.0, 0.0, 0.0),
    12: (14.684, -1.759e-02, 1.8597e-03, -5.5074e-06, -6.751e-05, 0.0, 0.0, 0.0),
    13: (-2.2206, -3.4584e-03, -1.5871e-04, -1.4692e-05, -2.7034e-06, 0.0, 0.0, 0.0),
    14: (-0.23261, 9.8339e-05, -2.53e-04, -1.2192e-05, 2.2963e-06, 0.0, 0.0, 0.0),
    15: (-5.5214, -1.0674e-02, 1.9979e-03, -2.0937e-04, 8.1256e-06, 0.0, 0.0, 0.0),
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
