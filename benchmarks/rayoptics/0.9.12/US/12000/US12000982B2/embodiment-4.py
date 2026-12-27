"""US12000982B2/embodiment-4: miniature camera lens, 5 elements, 2.626 mm, f/2.25. RayOptics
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
EPD = 2.626 / 2.25
HALF_FIELD = 44.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.016, None),  # 1: stop
    (2.046, 0.706, (1.5444, 55.82)),
    (-7.431, 0.098, None),
    (-42.163, 0.211, (1.661, 20.53)),
    (4.851, 0.171, None),  # 5
    (18.471, 0.395, (1.5444, 55.82)),
    (18.396, 0.372, None),
    (-24.332, 0.496, (1.5346, 55.69)),
    (-1.352, 0.127, None),
    (0.687, 0.258, (1.5346, 55.69)),  # 10
    (0.457, 0.631, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.257, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.91193, -3.7039e-02, 4.022e-01, -7.6702e+00, 7.9041e+01, -5.1101e+02, 2.0661e+03, -5.0601e+03, 6.8445e+03, -3.9202e+03),
    3: (93.364, -7.8346e-02, -1.8299e+00, 1.9542e+01, -1.355e+02, 5.9261e+02, -1.6313e+03, 2.7493e+03, -2.5936e+03, 1.0482e+03),
    4: (-886.89, -1.137e-01, -7.2476e-01, 4.4519e+00, -1.6182e+01, 7.2595e+00, 1.4383e+02, -4.8599e+02, 6.5542e+02, -3.3674e+02),
    5: (0.66649, -5.3902e-02, -1.808e-01, 2.8696e+00, -1.8219e+01, 6.2609e+01, -1.3576e+02, 1.8726e+02, -1.5149e+02, 5.4632e+01),
    6: (124.95, -3.404e-01, 1.1121e+00, -7.1623e+00, 3.3245e+01, -1.0351e+02, 2.0536e+02, -2.5353e+02, 1.7607e+02, -5.0745e+01),
    7: (-194.72, -3.1728e-01, 7.4093e-01, -4.4928e+00, 1.6986e+01, -4.067e+01, 6.1265e+01, -5.6613e+01, 2.9156e+01, -6.2872e+00),
    8: (173.13, 2.5104e-01, -1.7699e+00, 5.9628e+00, -1.4054e+01, 2.1584e+01, -2.0993e+01, 1.2349e+01, -3.9511e+00, 5.1735e-01),
    9: (-1.5193, -1.7828e-01, 8.9742e-01, -2.6024e+00, 4.4509e+00, -4.9847e+00, 3.7202e+00, -1.7316e+00, 4.4539e-01, -4.7914e-02),
    10: (-4.9809, -4.3855e-01, 1.3056e-01, 9.5757e-02, -8.5964e-02, 2.4586e-02, -1.0552e-03, -9.4009e-04, 2.0116e-04, -1.283e-05),
    11: (-2.4613, -3.8674e-01, 3.6425e-01, -2.3001e-01, 9.9093e-02, -2.8815e-02, 5.5124e-03, -6.6142e-04, 4.4951e-05, -1.3166e-06),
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
