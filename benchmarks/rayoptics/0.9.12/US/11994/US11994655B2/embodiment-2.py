"""US11994655B2/embodiment-2: miniature camera lens, 9 elements, 7.637 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 7.637 / 1.6
HALF_FIELD = 38.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.94, None),  # 1: stop
    (3.378, 0.729, (1.5444, 55.82)),
    (3.569, 0.175, None),
    (3.425, 0.663, (1.5444, 55.82)),
    (11.804, 0.46, None),  # 5
    (13.8, 0.3, (1.661, 20.53)),
    (6.893, 0.622, None),
    (-16.108, 0.619, (1.5444, 55.82)),
    (-6.611, 0.04, None),
    (-28.738, 0.835, (1.5661, 37.71)),  # 10
    (-7.523, 0.079, None),
    (-5.228, 0.4, (1.661, 20.53)),
    (-11.261, 0.655, None),
    (-19.123, 0.676, (1.5444, 55.82)),
    (-6.084, 0.05, None),  # 15
    (15.599, 1.188, (1.5661, 37.71)),
    (-296.168, 0.994, None),
    (-4.607, 0.5, (1.5346, 55.69)),
    (8.614, 0.6, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.246, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1833, 2.3029e-03, 1.3636e-04, 7.8125e-05, -1.1858e-06, -3.7723e-06, 8.0581e-07, -4.3025e-08),
    3: (-6.641, 3.391e-03, -3.2119e-03, 1.1372e-03, -2.4843e-04, 3.5831e-05, -2.8318e-06, 9.2855e-08),
    4: (-5.4471, 3.7709e-03, -3.117e-03, 6.1942e-04, -8.2024e-05, 1.1293e-05, -1.2995e-06, 7.3694e-08),
    5: (-14.548, -2.5175e-04, -8.634e-04, -7.069e-05, 1.2237e-04, -3.9557e-05, 5.7329e-06, -3.1762e-07),
    6: (-48.724, -3.5724e-03, -5.5692e-04, 5.7303e-04, -1.7802e-04, 9.607e-06, 3.8512e-06, -4.8951e-07),
    7: (-0.21421, -1.582e-03, -4.6138e-04, 8.9849e-04, -3.5976e-04, 6.8999e-05, -4.9243e-06, 5.7889e-08),
    8: (20.3, -1.1623e-03, -6.9905e-04, 2.8191e-04, -2.1717e-04, 1.1116e-04, -2.1079e-05, 1.3613e-06),
    9: (-2.2971, 1.0623e-02, -1.0112e-02, 4.4411e-03, -1.3777e-03, 3.062e-04, -3.7396e-05, 1.7689e-06),
    10: (52.716, 7.7901e-03, -9.0088e-03, 3.9524e-03, -1.1083e-03, 1.9401e-04, -1.8295e-05, 6.8996e-07),
    11: (3.7354, 4.6846e-04, -1.3885e-03, 5.3972e-04, -1.5953e-04, 2.0595e-05, -8.3731e-07, -8.6997e-09),
    12: (-5.4994, 4.3059e-03, -1.1322e-03, -4.156e-04, 2.1904e-04, -3.6241e-05, 2.5731e-06, -6.6891e-08),
    13: (2.1104, 1.4872e-03, 7.0551e-04, -1.0573e-03, 3.3786e-04, -4.7186e-05, 3.0996e-06, -7.8265e-08),
    14: (17.093, -1.6863e-03, 1.2482e-03, -5.5299e-04, 1.0104e-04, -9.0727e-06, 3.8601e-07, -6.0482e-09),
    15: (-4.987, 1.186e-03, -3.745e-04, 1.3879e-04, -2.2162e-05, 1.9379e-06, -8.8576e-08, 1.6028e-09),
    16: (-88.229, -7.7551e-04, -3.9763e-04, 5.1492e-05, -5.4874e-06, 4.2889e-07, -1.659e-08, 2.3487e-10),
    17: (-99.0, -1.822e-03, 8.412e-04, -2.1813e-04, 2.3841e-05, -1.3853e-06, 4.1776e-08, -5.0826e-10),
    18: (-1.0224, -5.672e-04, 2.0711e-04, -2.4329e-05, 2.3703e-06, -1.2347e-07, 3.323e-09, -3.6877e-11),
    19: (-9.4404, -1.9353e-03, -1.9846e-04, 3.378e-05, -2.1335e-06, 6.971e-08, -1.1824e-09, 8.1907e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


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
