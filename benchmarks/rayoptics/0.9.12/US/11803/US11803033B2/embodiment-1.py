"""US11803033B2/embodiment-1: wide-angle lens, 5 elements, 2.135 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 2.135 / 2.25
HALF_FIELD = 59.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.923, None),  # 1: stop
    (-6.27, 0.327, (1.5444, 55.82)),
    (10.435, 0.609, None),
    (3.197, 0.651, (1.5444, 55.82)),
    (-4.346, 0.174, None),  # 5
    (2.65, 0.231, (1.661, 20.53)),
    (2.459, 0.133, None),
    (-7.36, 1.08, (1.5444, 55.82)),
    (-0.947, 0.097, None),
    (2.873, 0.717, (1.6701, 19.39)),  # 10
    (0.929, 0.488, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.396, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (15.679, 3.3535e-01, -3.5255e-01, 4.2214e-01, -3.3824e-01, 6.4943e-02, 1.6835e-01, -1.7693e-01, 7.1664e-02, -1.0886e-02),
    3: (-62.628, 3.3991e-01, 9.4364e-01, -8.042e+00, 3.2372e+01, -7.9036e+01, 1.2092e+02, -1.1247e+02, 5.758e+01, -1.2374e+01),
    4: (-9.4953, 2.6528e-01, -6.8222e+00, 9.8712e+01, -8.7713e+02, 4.8644e+03, -1.6942e+04, 3.5847e+04, -4.1992e+04, 2.0852e+04),
    5: (15.231, -8.7533e-02, -2.8214e+00, 2.7033e+01, -1.4875e+02, 5.0165e+02, -1.0696e+03, 1.4042e+03, -1.0369e+03, 3.2933e+02),
    6: (-60.16, 4.9281e-02, -1.8583e+00, 5.2057e+00, -7.4473e+00, 3.6254e+00, -5.8858e-01, 6.437e+00, -9.7696e+00, 4.0536e+00),
    7: (-21.524, 3.0462e-01, -2.305e+00, 6.7327e+00, -1.1948e+01, 1.3953e+01, -1.1075e+01, 5.9194e+00, -1.9318e+00, 2.8498e-01),
    8: (11.382, 3.8403e-01, -1.1277e+00, 1.7069e+00, -7.8527e-01, -1.0747e+00, 1.7822e+00, -1.0728e+00, 2.9916e-01, -3.2105e-02),
    9: (-1.9436, -1.2917e-02, -1.1493e-01, 8.6616e-03, 5.1052e-01, -1.097e+00, 1.1101e+00, -5.9324e-01, 1.6028e-01, -1.7178e-02),
    10: (-51.85, 3.278e-02, -6.6413e-01, 1.3357e+00, -1.5885e+00, 1.1985e+00, -5.7937e-01, 1.7301e-01, -2.8809e-02, 2.0311e-03),
    11: (-3.3147, -2.474e-01, 2.2304e-01, -1.4496e-01, 6.4757e-02, -1.9743e-02, 4.0088e-03, -5.1672e-04, 3.8113e-05, -1.2198e-06),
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
