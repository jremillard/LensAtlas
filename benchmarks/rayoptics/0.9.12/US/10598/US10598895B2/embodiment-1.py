"""US10598895B2/embodiment-1: miniature camera lens, 7 elements, 3.805 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.805 / 2.2
HALF_FIELD = 38.375

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.04, None),  # 1: stop
    (1.6229, 0.2, (1.6713, 19.24)),
    (1.2957, 0.02, None),
    (1.9886, 0.429, (1.5445, 55.99)),
    (-132.8099, 0.03, None),  # 5
    (2.9276, 0.205, (1.6713, 19.24)),
    (2.5851, 0.562, None),
    (11.1477, 0.348, (1.9459, 17.98)),
    (6.3842, 0.331, None),
    (-3.4697, 0.865, (1.5352, 56.09)),  # 10
    (-0.87, 0.02, None),
    (49.7422, 0.205, (1.7292, 54.67)),
    (12.6898, 0.273, None),
    (3.5756, 0.402, (1.5388, 56.07)),
    (0.9025, 0.719, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.2681, -1.1246e-01, 1.2202e-01, -1.7685e-01, -7.2459e-02, 4.955e-02, 1.2034e-01, -6.5153e-02),
    3: (-8.348, 4.4758e-02, -7.8601e-02, 1.0492e-01, -2.9313e-01, 5.8566e-02, 1.8107e-01, -8.4809e-02),
    4: (-18.962, 2.6923e-02, 5.9818e-02, 1.5533e-01, -1.3298e-01, -6.034e-02, 1.8636e-01, -8.611e-02),
    5: (-98.504, -2.6433e-03, -1.0297e-01, 7.5748e-02, 1.262e-01, 2.793e-02, 1.1957e-01, -1.1089e-01),
    6: (0.0, -3.6074e-02, -1.6353e-01, -9.0603e-03, 9.3579e-02, 7.6667e-02, -5.8682e-02, 2.5335e-02),
    7: (0.0, -4.4444e-02, -4.7141e-02, -4.8412e-02, 4.2623e-02, 6.7553e-02, -3.4771e-02, 1.2558e-02),
    8: (56.271, -1.3891e-01, -6.9699e-03, -1.8851e-02, 2.6289e-02, 1.1561e-02, -3.3738e-02, 1.5856e-02),
    9: (-1.458, -1.0583e-01, 7.6343e-04, 2.6194e-03, 1.0687e-03, 1.7383e-03, -1.5481e-03, 1.866e-04),
    10: (1.6436, 1.3948e-02, 2.1054e-02, -9.9802e-03, -2.884e-05, 1.3467e-03, 3.6384e-04, -3.2125e-04),
    11: (-2.8139, -8.1146e-02, 3.3307e-02, -4.7333e-04, -3.3559e-04, -5.6742e-05, -3.4846e-06, -1.6351e-06),
    12: (68.925, 2.4122e-03, -1.161e-03, -1.3635e-04, -1.79e-04, 3.0655e-05, 7.3852e-06, -8.1133e-07),
    13: (19.309, -1.1044e-02, -1.4768e-04, -8.2184e-05, 6.8598e-07, 2.5392e-06, 4.4111e-07, 9.8262e-08),
    14: (-10.418, -2.3426e-02, -3.2202e-04, 1.5178e-04, 2.4596e-05, 1.5596e-06, -1.9803e-07, -9.8495e-08),
    15: (-4.6726, -2.4187e-02, 3.4334e-03, -4.6377e-04, 4.0938e-05, -2.4946e-06, -2.5154e-08, 1.1797e-08),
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
