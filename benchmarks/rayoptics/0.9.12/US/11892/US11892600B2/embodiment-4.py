"""US11892600B2/embodiment-4: miniature camera lens, 5 elements, 3.412 mm, f/2.45. RayOptics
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
EPD = 3.412 / 2.45
HALF_FIELD = 43.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.088, None),  # 1: stop
    (1.492, 0.433, (1.5444, 55.82)),
    (9.567, 0.068, None),
    (8.606, 0.215, (1.661, 20.53)),
    (2.827, 0.266, None),  # 5
    (4.15, 0.295, (1.5444, 55.82)),
    (4.445, 0.425, None),
    (-4.125, 0.503, (1.5444, 55.82)),
    (-1.248, 0.476, None),
    (2.182, 0.378, (1.5346, 55.69)),  # 10
    (0.852, 0.513, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.403, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.48019, -4.7469e-02, 3.3704e-02, 7.8691e-02, -6.4864e+00, 5.1039e+01, -1.9424e+02, 3.9152e+02, -4.0167e+02, 1.6491e+02),
    3: (-17.835, -2.3328e-01, 1.309e+00, -1.0871e+01, 7.5416e+01, -3.426e+02, 9.3255e+02, -1.479e+03, 1.269e+03, -4.577e+02),
    4: (-139.44, -1.7382e-01, 9.5576e-01, -8.3537e-01, -7.6669e+00, 4.53e+01, -1.5543e+02, 3.2956e+02, -3.6785e+02, 1.6282e+02),
    5: (4.3911, -1.1157e-01, 3.8491e-01, 2.2244e+00, -1.8236e+01, 6.8673e+01, -1.6711e+02, 2.6092e+02, -2.293e+02, 8.4507e+01),
    6: (-54.312, -1.8076e-01, -5.8404e-01, 5.2422e+00, -2.5564e+01, 7.8693e+01, -1.5255e+02, 1.7791e+02, -1.1326e+02, 3.0323e+01),
    7: (5.1515, -2.3024e-01, 9.6966e-02, -8.7555e-01, 4.2656e+00, -1.1533e+01, 1.8441e+01, -1.7595e+01, 9.2502e+00, -2.0313e+00),
    8: (7.0412, -8.2957e-03, 1.6054e-01, -1.0565e+00, 2.709e+00, -3.9503e+00, 3.4888e+00, -1.8456e+00, 5.3275e-01, -6.2941e-02),
    9: (-1.3527, -2.1328e-02, 1.2222e-01, -3.124e-01, 4.2001e-01, -2.858e-01, 1.1852e-01, -3.6487e-02, 8.2002e-03, -8.9169e-04),
    10: (-37.975, -3.0718e-01, 1.8865e-01, -4.7018e-02, -5.2173e-03, 7.213e-03, -2.1827e-03, 3.301e-04, -2.5571e-05, 8.0717e-07),
    11: (-5.2108, -1.7116e-01, 1.0425e-01, -4.0877e-02, 9.1472e-03, -7.0914e-04, -1.7894e-04, 5.4539e-05, -5.6781e-06, 2.1641e-07),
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
