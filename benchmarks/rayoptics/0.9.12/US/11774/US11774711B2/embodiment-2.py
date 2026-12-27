"""US11774711B2/embodiment-2: wide-angle lens, 5 elements, 2.606 mm, f/2.28. RayOptics 0.9.12.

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
EPD = 2.606 / 2.28
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.027, None),  # 1: stop
    (3.161, 0.467, (1.5444, 55.82)),
    (-9.442, 0.354, None),
    (3.33, 0.253, (1.661, 20.53)),
    (3.449, 0.177, None),  # 5
    (-2.002, 0.745, (1.5444, 55.82)),
    (-0.871, 0.03, None),
    (2.798, 0.31, (1.67, 19.39)),
    (1.335, 0.272, None),
    (0.982, 0.32, (1.6153, 25.94)),  # 10
    (0.734, 0.38, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.452, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (16.131, -1.9541e-01, 6.1455e-01, -1.0222e+01, 8.0569e+01, -4.2903e+02, 1.5521e+03, -3.6526e+03, 4.9717e+03, -2.9356e+03),
    3: (35.913, -2.9042e-01, 1.726e+00, -2.2113e+01, 1.6488e+02, -7.7258e+02, 2.2986e+03, -4.2132e+03, 4.3393e+03, -1.9185e+03),
    4: (7.7831, -3.31e-01, 1.3998e-02, -1.573e+00, 5.5406e+00, -9.9814e+00, 4.6787e+00, 1.7297e+01, -2.8376e+01, 1.2584e+01),
    5: (3.5713, -2.1589e-01, 6.5918e-01, -4.1967e+00, 1.3743e+01, -2.8391e+01, 3.7535e+01, -3.0091e+01, 1.3302e+01, -2.5134e+00),
    6: (-0.66391, -1.4032e-01, 1.9274e+00, -8.7463e+00, 2.655e+01, -5.4008e+01, 7.1279e+01, -5.775e+01, 2.5981e+01, -4.969e+00),
    7: (-0.6601, 2.8373e-01, 2.2499e-01, -3.8777e+00, 1.3528e+01, -2.5487e+01, 2.8992e+01, -1.9749e+01, 7.4222e+00, -1.1831e+00),
    8: (-99.0, 5.9559e-01, -1.7482e+00, 2.7223e+00, -2.9721e+00, 2.2621e+00, -1.1534e+00, 3.7006e-01, -6.6863e-02, 5.1571e-03),
    9: (-10.787, 2.856e-01, -7.8793e-01, 8.941e-01, -6.6189e-01, 3.3104e-01, -1.0759e-01, 2.1511e-02, -2.3942e-03, 1.1335e-04),
    10: (-1.9369, -5.359e-01, 4.3714e-01, -3.5668e-01, 2.1578e-01, -7.8848e-02, 1.68e-02, -1.9935e-03, 1.1416e-04, -1.9582e-06),
    11: (-3.3325, -2.5431e-01, 1.3414e-01, -3.6079e-02, 9.1793e-04, 3.1907e-03, -1.3063e-03, 2.5671e-04, -2.5695e-05, 1.0396e-06),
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
