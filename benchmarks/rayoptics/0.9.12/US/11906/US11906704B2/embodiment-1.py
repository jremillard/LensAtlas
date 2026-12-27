"""US11906704B2/embodiment-1: wide-angle lens, 6 elements, 2.918 mm, f/2.15. RayOptics 0.9.12.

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
EPD = 2.918 / 2.15
HALF_FIELD = 51.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.644, None),  # 1: stop
    (-4.951, 0.554, (1.5661, 37.71)),
    (-15.286, 0.891, None),
    (1.912, 0.331, (1.5346, 55.69)),
    (4.443, 0.225, None),  # 5
    (9.722, 0.695, (1.5444, 55.82)),
    (-2.016, 0.085, None),
    (24.589, 0.25, (1.67, 19.39)),
    (4.934, 0.9, None),
    (-2.108, 0.662, (1.5346, 55.69)),  # 10
    (-0.677, 0.067, None),
    (14.181, 0.354, (1.5661, 37.71)),
    (0.716, 0.55, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.199, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (2.1127, 1.1228e-01, -3.7109e-02, 1.4955e-02, -4.7979e-03, 1.1781e-03, -1.9867e-04, 1.4653e-05, 0.0, 0.0),
    3: (57.206, 1.6311e-01, -3.1897e-02, 2.1465e-02, -3.6603e-03, 2.7388e-03, 5.3298e-04, -9.6016e-04, 0.0, 0.0),
    4: (1.0121, 6.9851e-02, -2.6522e-02, 1.3315e-01, -1.2673e-01, -2.7958e-01, 8.1962e-01, -5.8125e-01, 0.0, 0.0),
    5: (22.686, 4.7418e-02, 3.6676e-02, -2.9137e-01, 1.4505e+00, -3.5551e+00, 4.5373e+00, -2.3279e+00, 0.0, 0.0),
    6: (97.454, -2.4104e-02, -3.7267e-02, -1.2765e-01, 3.2444e-01, -5.9418e-01, 4.6996e-01, -5.7148e-02, 0.0, 0.0),
    7: (1.6777, -2.0686e-01, 4.7206e-01, -1.0761e+00, 1.5677e+00, -1.3599e+00, 6.1153e-01, -9.7321e-02, 0.0, 0.0),
    8: (76.949, -3.3587e-01, 4.2734e-01, -8.4069e-01, 8.7173e-01, -8.9404e-03, -9.6024e-01, 1.0027e+00, -3.6227e-01, 0.0),
    9: (-73.062, -6.7871e-02, 3.3163e-02, -8.8733e-02, 1.6675e-01, -1.6641e-01, 1.1305e-01, -4.4198e-02, 6.8069e-03, 0.0),
    10: (-1.2588, -1.26e-01, 8.2327e-02, -5.5683e-02, 1.2774e-01, -1.2588e-01, 5.1236e-02, -6.0187e-03, -1.2552e-03, 2.7855e-04),
    11: (-4.1465, -2.6247e-01, 2.8898e-01, -3.528e-01, 3.7269e-01, -2.4031e-01, 9.3404e-02, -2.1858e-02, 2.8645e-03, -1.6225e-04),
    12: (33.132, -1.0651e-01, -1.1831e-02, 4.092e-02, -1.8889e-02, -2.5809e-03, 4.7254e-03, -1.5322e-03, 2.1249e-04, -1.115e-05),
    13: (-5.7706, -5.3528e-02, 7.1597e-03, 6.9688e-03, -5.1242e-03, 1.6605e-03, -3.0984e-04, 3.4181e-05, -2.078e-06, 5.3672e-08),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
