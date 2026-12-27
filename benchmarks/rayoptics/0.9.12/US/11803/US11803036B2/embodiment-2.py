"""US11803036B2/embodiment-2: wide-angle lens, 6 elements, 3.107 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 3.107 / 2.24
HALF_FIELD = 54.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.628, None),  # 1: stop
    (11.978, 0.257, (1.5346, 55.69)),
    (2.064, 0.452, None),
    (2.533, 0.771, (1.5444, 55.82)),
    (-3.94, 0.302, None),  # 5
    (6.154, 0.299, (1.67, 19.39)),
    (2.781, 0.2, None),
    (11.931, 1.084, (1.5444, 55.82)),
    (-1.477, 0.197, None),
    (4.216, 0.412, (1.67, 19.39)),  # 10
    (2.131, 0.401, None),
    (1.259, 0.456, (1.5444, 55.82)),
    (0.807, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.524, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-39.645, 1.9272e-01, -7.2851e-02, -2.4866e-01, 1.0074e+00, -1.9602e+00, 2.2525e+00, -1.5559e+00, 5.9791e-01, -9.8177e-02),
    3: (3.6649, 2.9248e-01, -3.6795e-01, 4.8768e-01, 7.6716e+00, -5.4308e+01, 1.6753e+02, -2.7551e+02, 2.3439e+02, -8.1281e+01),
    4: (0.75602, -1.4232e-02, 4.581e-01, -3.8374e+00, 1.9253e+01, -6.1751e+01, 1.2428e+02, -1.5187e+02, 1.028e+02, -2.9509e+01),
    5: (14.554, -1.0945e-01, 3.7176e-02, -1.0541e-01, 6.248e-02, 6.5755e-01, -1.9388e+00, 2.2972e+00, -1.4083e+00, 4.551e-01),
    6: (-234.25, -3.5434e-01, 4.7164e-01, -1.3713e+00, 2.6346e+00, -3.4733e+00, 3.3257e+00, -2.2062e+00, 8.3314e-01, -9.3239e-02),
    7: (-91.891, -1.3736e-01, 7.0333e-02, -1.3448e-01, 2.1273e-01, -2.2042e-01, 1.9907e-01, -1.3187e-01, 4.89e-02, -6.2666e-03),
    8: (2.9561, -1.8591e-01, 4.5614e-01, -6.3647e-01, 5.8253e-01, -3.3691e-01, 1.1383e-01, -1.7561e-02, -4.3877e-04, 3.4034e-04),
    9: (-0.89891, -9.8277e-02, 3.2401e-01, -5.0961e-01, 5.3795e-01, -3.7121e-01, 1.6767e-01, -4.7254e-02, 7.4332e-03, -4.9403e-04),
    10: (1.4206, -2.6291e-02, 2.7221e-03, -6.4482e-02, 6.2079e-02, -2.5395e-02, 2.9091e-03, 9.2296e-04, -2.8467e-04, 2.1126e-05),
    11: (-2.8564, 3.0796e-02, -1.3566e-01, 1.0961e-01, -5.0352e-02, 1.3998e-02, -2.3085e-03, 2.0783e-04, -7.905e-06, 5.4273e-09),
    12: (-7.3625, -2.0142e-01, 8.2818e-02, -2.8302e-02, 1.1157e-02, -3.3878e-03, 6.3824e-04, -7.0487e-05, 4.209e-06, -1.0532e-07),
    13: (-4.1922, -1.7283e-01, 1.0081e-01, -4.4117e-02, 1.3521e-02, -2.7213e-03, 3.4965e-04, -2.7635e-05, 1.2271e-06, -2.3492e-08),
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
