"""US12000982B2/embodiment-3: miniature camera lens, 5 elements, 2.806 mm, f/2.25. RayOptics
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
EPD = 2.806 / 2.25
HALF_FIELD = 44.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.093, None),  # 1: stop
    (1.965, 0.695, (1.5444, 55.82)),
    (-8.192, 0.097, None),
    (-198.418, 0.211, (1.661, 20.53)),
    (3.818, 0.133, None),  # 5
    (9.882, 0.442, (1.5444, 55.82)),
    (16.157, 0.227, None),
    (-8.024, 0.579, (1.5346, 55.69)),
    (-1.384, 0.172, None),
    (1.293, 0.489, (1.5346, 55.69)),  # 10
    (0.677, 0.431, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.38, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.75663, -4.4565e-02, 5.3215e-01, -7.553e+00, 6.2194e+01, -3.2673e+02, 1.0869e+03, -2.2178e+03, 2.5295e+03, -1.2347e+03),
    3: (110.82, -1.5209e-01, -2.0838e-01, 1.9596e+00, -2.0652e+01, 1.2425e+02, -4.2511e+02, 8.382e+02, -8.913e+02, 3.9678e+02),
    4: (-900.0, -1.495e-01, -4.6781e-01, 4.4965e+00, -3.4404e+01, 1.5153e+02, -3.9201e+02, 5.9319e+02, -4.8601e+02, 1.6395e+02),
    5: (2.0526, -7.7265e-02, -2.0781e-02, 2.2669e+00, -1.6742e+01, 5.964e+01, -1.2583e+02, 1.6004e+02, -1.1474e+02, 3.6004e+01),
    6: (104.08, -2.5835e-01, 4.0848e-01, -2.3835e+00, 1.686e+01, -7.4765e+01, 1.8992e+02, -2.8178e+02, 2.2615e+02, -7.4729e+01),
    7: (-31.139, -1.8336e-01, -5.8365e-03, -2.2586e+00, 1.2781e+01, -3.5777e+01, 5.8106e+01, -5.6121e+01, 2.9743e+01, -6.536e+00),
    8: (50.527, 2.0101e-01, -9.5263e-01, 1.7575e+00, -3.5343e+00, 6.7287e+00, -8.4171e+00, 5.7916e+00, -1.7974e+00, 1.3018e-01),
    9: (-1.42, -1.1883e-01, 3.8991e-01, -1.1706e+00, 1.9179e+00, -1.9596e+00, 1.4689e+00, -7.5785e-01, 2.2362e-01, -2.7537e-02),
    10: (-10.56, -3.0551e-01, -1.9281e-01, 5.5358e-01, -4.7912e-01, 2.263e-01, -6.0949e-02, 8.601e-03, -4.4937e-04, -8.7382e-06),
    11: (-2.752, -3.2979e-01, 3.1166e-01, -2.054e-01, 9.4789e-02, -3.0361e-02, 6.5561e-03, -9.0599e-04, 7.2011e-05, -2.4923e-06),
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
