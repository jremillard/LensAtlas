"""US11782244B2/embodiment-1: wide-angle lens, 5 elements, 1.86 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 1.86 / 2.24
HALF_FIELD = 59.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (-6.161, 0.281, (1.5444, 55.82)),
    (2.562, 0.589, None),
    (2.254, 0.599, (1.5444, 55.82)),
    (-2.33, 0.163, None),  # 5
    (2.71, 0.226, (1.67, 19.39)),
    (1.86, 0.14, None),
    (23.307, 0.947, (1.5346, 55.69)),
    (-1.019, 0.173, None),
    (1.994, 0.5, (1.67, 19.39)),  # 10
    (0.856, 0.439, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.429, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-23.329, 6.6984e-01, -1.0982e+00, 1.8112e+00, -2.221e+00, 1.7052e+00, -5.2358e-01, -2.9414e-01, 2.9824e-01, -7.1751e-02),
    3: (8.0803, 8.4596e-01, 5.9235e-01, -1.1974e+01, 7.1692e+01, -2.2475e+02, 3.8215e+02, -2.5254e+02, -1.2232e+02, 1.7438e+02),
    4: (0.78655, 2.8493e-01, -1.1334e+01, 2.4628e+02, -3.1773e+03, 2.5213e+04, -1.2481e+05, 3.7516e+05, -6.26e+05, 4.4442e+05),
    5: (6.7437, -2.6633e-01, -1.994e+00, 4.2684e+01, -4.0235e+02, 2.1772e+03, -7.1505e+03, 1.4028e+04, -1.5112e+04, 6.867e+03),
    6: (-40.387, -6.0279e-01, 2.3074e+00, -2.0373e+01, 1.2144e+02, -4.4683e+02, 9.9806e+02, -1.3061e+03, 8.9854e+02, -2.4052e+02),
    7: (-36.787, 2.0628e-01, -2.9925e+00, 1.5289e+01, -4.8377e+01, 9.9276e+01, -1.2955e+02, 1.021e+02, -4.3499e+01, 7.4995e+00),
    8: (-99.004, 1.2241e-01, -9.4114e-01, 4.0587e+00, -1.0636e+01, 1.8213e+01, -2.0362e+01, 1.4303e+01, -5.7519e+00, 1.0139e+00),
    9: (-1.0298, -7.9302e-02, 9.1156e-01, -3.3122e+00, 7.502e+00, -1.0637e+01, 9.4324e+00, -5.0572e+00, 1.4954e+00, -1.8713e-01),
    10: (-34.789, -1.7966e-01, -2.4913e-01, 5.9526e-01, -5.6204e-01, 1.1939e-01, 2.1251e-01, -2.1466e-01, 8.544e-02, -1.2888e-02),
    11: (-4.608, -2.6034e-01, 2.2029e-01, -1.3426e-01, 5.2764e-02, -1.2357e-02, 1.1109e-03, 1.9178e-04, -5.9911e-05, 4.6543e-06),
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
