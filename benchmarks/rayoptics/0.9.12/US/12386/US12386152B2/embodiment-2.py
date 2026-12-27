"""US12386152B2/embodiment-2: miniature camera lens, 7 elements, 6.91 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 6.91 / 2.1
HALF_FIELD = 41.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.543, None),  # 1: stop
    (2.605, 0.798, (1.5346, 55.69)),
    (25.538, 0.084, None),
    (-423.49, 0.37, (1.5346, 55.69)),
    (-85.616, 0.05, None),  # 5
    (40.913, 0.33, (1.67, 19.39)),
    (4.487, 0.11, None),
    (5.808, 0.392, (1.67, 19.39)),
    (11.759, 0.391, None),
    (-18.067, 0.701, (1.5444, 55.82)),  # 10
    (-8.321, 0.876, None),
    (312.514, 1.077, (1.5661, 37.71)),
    (-13.85, 1.161, None),
    (-7.392, 0.61, (1.5438, 56.03)),
    (4.77, 0.5, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.201, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.14057, -2.11e-03, -2.8e-03, 3.7671e-03, -3.454e-03, 1.687e-03, -4.4471e-04, 4.7032e-05, 0.0, 0.0),
    3: (0.0, 3.2496e-03, -4.4808e-03, 8.1033e-03, -9.0263e-03, 4.9803e-03, -1.3762e-03, 1.5947e-04, 0.0, 0.0),
    4: (0.0, 1.2355e-02, -7.4991e-03, 6.2471e-03, -7.8641e-03, 4.7902e-03, -1.34e-03, 1.4811e-04, 0.0, 0.0),
    5: (0.0, -9.788e-03, 2.1445e-02, -3.0485e-02, 1.9039e-02, -5.8149e-03, 7.224e-04, -8.9926e-06, 0.0, 0.0),
    6: (0.0, -2.796e-02, 4.3881e-02, -3.2849e-02, 3.0209e-03, 1.8786e-02, -1.8029e-02, 7.978e-03, -1.8126e-03, 1.7258e-04),
    7: (0.0, -2.0972e-02, 2.5035e-02, 9.4912e-03, -5.9273e-02, 8.6006e-02, -6.8607e-02, 3.2289e-02, -8.4129e-03, 9.4102e-04),
    8: (0.0, -8.4255e-03, 1.3621e-03, 4.4963e-03, -7.8098e-03, 5.1512e-03, -1.329e-03, 1.256e-04, 0.0, 0.0),
    9: (0.0, 7.6872e-04, -1.6916e-03, -3.0416e-03, 1.2731e-02, -1.9277e-02, 1.6182e-02, -7.811e-03, 2.1086e-03, -2.447e-04),
    10: (0.0, -2.0586e-02, -1.5161e-02, 3.0624e-02, -3.8858e-02, 2.6063e-02, -9.3207e-03, 1.3955e-03, 0.0, 0.0),
    11: (0.0, -2.5333e-02, -2.651e-03, 3.45e-03, -4.0736e-03, 2.1095e-03, -5.7077e-04, 6.2789e-05, 0.0, 0.0),
    12: (0.0, -1.992e-02, 4.4647e-03, -1.2576e-02, 1.1486e-02, -6.2532e-03, 2.0691e-03, -4.1358e-04, 4.5743e-05, -2.1215e-06),
    13: (0.0, -2.6799e-03, -2.2834e-03, -2.6059e-04, 3.9773e-04, -1.3572e-04, 2.3967e-05, -2.3026e-06, 1.1383e-07, -2.2711e-09),
    14: (0.0, -3.5674e-02, 5.5083e-03, -3.8383e-04, 2.4187e-05, -2.0299e-06, 1.3814e-07, -5.5668e-09, 1.1772e-10, -1.0144e-12),
    15: (-1.0, -3.5016e-02, 5.8045e-03, -7.3608e-04, 6.6098e-05, -3.9562e-06, 1.4612e-07, -2.9602e-09, 2.4928e-11, 0.0),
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
