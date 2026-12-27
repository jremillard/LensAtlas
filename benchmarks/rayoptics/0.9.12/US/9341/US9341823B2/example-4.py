"""US9341823B2/example-4: miniature camera lens, 5 elements, 2.924 mm, f/2.46. RayOptics 0.9.12.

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
EPD = 2.924 / 2.46
HALF_FIELD = 37.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.165, None),  # 1: stop
    (0.995, 0.436, (1.544, 55.57)),
    (41.133, 0.046, None),
    (-6.09, 0.21, (1.639, 23.25)),
    (4.868, 0.297, None),  # 5
    (-22.161, 0.25, (1.535, 55.66)),
    (97.647, 0.26, None),
    (-2.347, 0.305, (1.639, 23.25)),
    (-3.103, 0.067, None),
    (1.167, 0.54, (1.535, 55.66)),  # 10
    (0.966, 0.4, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.327, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.537e-02, 2.478e-01, -1.793e+00, 3.638e+00, -4.291e+00, -4.355e+00, 0.0),
    3: (0.0, -1.98e-02, -2.022e+00, 1.208e+01, -4.154e+01, 6.013e+01, -2.592e+01, 0.0),
    4: (-273.8, 8.902e-02, -1.174e+00, 1.112e+01, -4.127e+01, 6.352e+01, -2.292e+01, 0.0),
    5: (57.47, 1.962e-01, 8.527e-01, -3.071e+00, 1.244e+01, -3.13e+01, 3.811e+01, 0.0),
    6: (0.0, -2.985e-01, 1.223e-01, -1.066e+01, 7.831e+01, -2.544e+02, 3.999e+02, -2.538e+02),
    7: (0.0, 2.091e-01, -2.426e+00, 3.41e+00, 5.613e+00, -2.507e+01, 3.183e+01, -1.423e+01),
    8: (-16.59, 1.425e+00, -5.216e+00, 1.061e+01, -1.625e+01, 1.675e+01, -1.029e+01, 2.762e+00),
    9: (2.876, 8.654e-01, -2.054e+00, 2.376e+00, -1.755e+00, 7.901e-01, -1.797e-01, 1.276e-02),
    10: (-2.903, -6.73e-01, 4.491e-01, -1.855e-01, 9.506e-02, -4.492e-02, 1.156e-02, -1.159e-03),
    11: (-4.835, -3.501e-01, 2.793e-01, -1.994e-01, 1.109e-01, -4.08e-02, 8.228e-03, -6.693e-04),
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
