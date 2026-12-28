"""US10451849B2/embodiment-2: miniature camera lens, 7 elements, 3.911 mm, f/2.15. RayOptics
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
EPD = 3.911 / 2.15
HALF_FIELD = 37.51

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (3.0224, 0.18, (1.6713, 19.24)),
    (1.9826, 0.128, None),
    (2.2957, 0.515, (1.5445, 55.99)),
    (757.7666, 0.08, None),  # 5
    (2.5827, 0.304, (1.6713, 19.24)),
    (2.9073, 0.457, None),
    (8.0895, 0.427, (1.6713, 19.24)),
    (4.3446, 0.351, None),
    (-7.0928, 1.049, (1.5352, 56.12)),  # 10
    (-0.9999, 0.02, None),
    (8.816, 0.216, (1.5352, 56.12)),
    (4.9336, 0.1, None),
    (4.8367, 0.624, (1.729, 54.04)),
    (1.2309, 1.154, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.133, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.76867, -3.2568e-02, -3.1546e-03, 7.0293e-03, 2.8051e-03, -8.2506e-03, 4.8167e-03, -7.8343e-05),
    3: (-1.8871, -1.6083e-02, -4.9654e-03, 2.3443e-03, -9.2327e-04, -8.5031e-03, 3.4775e-03, 4.2338e-04),
    4: (-2.7129, -1.1814e-02, -3.3686e-02, -2.8723e-02, -9.2662e-03, 2.9156e-03, -1.5676e-02, -6.5892e-04),
    5: (0.0, -6.8397e-02, -2.9595e-02, -1.4136e-02, -5.0666e-03, 2.4324e-03, 1.8264e-03, -2.6297e-03),
    6: (0.0, 2.6108e-04, 7.014e-03, 2.3698e-03, -9.0093e-04, 5.0243e-03, 3.0236e-03, -6.1613e-04),
    7: (0.0, -1.7793e-03, 6.2396e-03, 2.8604e-03, -3.8276e-03, -5.6801e-03, 5.9042e-04, 5.5056e-03),
    8: (-11.459, -1.1167e-01, -1.7202e-02, -8.8605e-03, 1.2448e-02, -2.7423e-03, 3.523e-03, -5.6388e-03),
    9: (8.7117, -7.1974e-02, -6.1045e-03, 2.8716e-03, 5.7706e-04, -4.6967e-04, 3.6528e-05, -6.4232e-05),
    10: (-19.428, 6.2216e-03, 1.7959e-02, -7.4009e-03, -7.0502e-05, 4.4942e-04, -7.2337e-06, -1.3577e-06),
    11: (-3.1093, -5.8485e-02, 2.0565e-02, -1.8595e-03, 5.9533e-04, -2.6372e-06, -1.519e-06, -3.6699e-07),
    12: (7.5449, -2.6848e-02, 1.8832e-03, 1.7168e-04, -1.1036e-05, 2.3762e-07, 3.2411e-08, 9.6293e-09),
    13: (-0.85184, -2.6105e-03, -3.3339e-04, -4.049e-05, -3.0696e-07, 9.3497e-08, 2.7507e-08, 2.192e-10),
    14: (-3.7909, -1.9366e-03, 1.6256e-06, -5.9583e-06, 1.6653e-06, 1.2047e-09, 6.2093e-09, 5.8716e-10),
    15: (-6.1577, -1.1805e-02, 1.8754e-03, -1.8869e-04, 9.6675e-06, -3.8033e-08, 5.8657e-09, -3.0728e-10),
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
