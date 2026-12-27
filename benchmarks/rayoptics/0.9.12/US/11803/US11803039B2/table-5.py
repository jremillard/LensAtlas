"""US11803039B2/table-5: wide-angle lens, 6 elements, 2.278 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 2.278 / 2.04
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.952, None),  # 1: stop
    (-2.888, 0.542, (1.5444, 55.82)),
    (63.253, 0.662, None),
    (2.768, 0.427, (1.6153, 25.94)),
    (5.171, 0.339, None),  # 5
    (4.281, 0.601, (1.435, 94)),
    (-2.904, 0.316, None),
    (5.138, 0.268, (1.67, 19.39)),
    (3.515, 0.213, None),
    (-31.764, 1.2, (1.5444, 55.82)),  # 10
    (-0.952, 0.05, None),
    (2.693, 0.534, (1.5876, 29.04)),
    (0.81, 0.738, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.439, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-24.135, 1.0909e-01, -5.8578e-02, 2.7701e-02, -9.7532e-03, 2.4298e-03, -4.0556e-04, 4.199e-05, -2.3227e-06, 4.6941e-08),
    3: (99.0, 2.8048e-01, -2.3097e-01, 2.74e-01, -2.9018e-01, 2.2964e-01, -1.2132e-01, 3.8445e-02, -6.531e-03, 4.5667e-04),
    4: (-25.079, 1.5458e-01, -3.4498e-01, 5.6317e-01, -8.2414e-01, 7.8765e-01, -4.524e-01, 1.5377e-01, -2.8917e-02, 2.3444e-03),
    5: (12.625, -8.6339e-03, -1.0042e-01, 4.5509e-01, -1.8323e+00, 4.4772e+00, -6.5261e+00, 5.754e+00, -2.8444e+00, 6.1394e-01),
    6: (0.0, 2.2673e-03, -3.9948e-02, 4.3972e-01, -3.4029e+00, 1.3211e+01, -2.9948e+01, 3.9078e+01, -2.7262e+01, 7.6632e+00),
    7: (-3.0572, -1.232e-01, -8.8614e-02, 6.0005e-01, -2.7419e+00, 7.2726e+00, -1.2082e+01, 1.1912e+01, -6.2848e+00, 1.2745e+00),
    8: (0.0, -2.2595e-01, 2.4495e-01, -9.2681e-01, 1.8204e+00, -1.8339e+00, 3.2537e-01, 1.1512e+00, -1.0767e+00, 3.0238e-01),
    9: (-16.981, -1.1667e-01, 1.7487e-01, -4.7808e-01, 7.9796e-01, -8.4176e-01, 5.6916e-01, -2.3785e-01, 5.5532e-02, -5.4933e-03),
    10: (98.989, -1.4679e-02, 4.1514e-02, -4.8646e-02, 4.2724e-02, -2.7154e-02, 1.2019e-02, -3.4703e-03, 5.6345e-04, -3.7718e-05),
    11: (-3.8142, -7.2176e-02, -5.0714e-03, 6.8354e-02, -8.3275e-02, 5.8632e-02, -2.3674e-02, 5.3658e-03, -6.3768e-04, 3.1029e-05),
    12: (-0.27514, -1.4211e-01, 4.1886e-02, -1.0759e-02, 2.4586e-03, -3.3854e-04, 5.3114e-06, 4.7897e-06, -5.6151e-07, 1.9894e-08),
    13: (-4.1641, -5.7287e-02, 1.9115e-02, -4.9859e-03, 8.9701e-04, -1.054e-04, 7.682e-06, -3.3055e-07, 7.6773e-09, -7.433e-11),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
