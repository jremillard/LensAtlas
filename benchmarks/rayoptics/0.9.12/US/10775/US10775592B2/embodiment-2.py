"""US10775592B2/embodiment-2: miniature camera lens, 6 elements, 4.05 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.05 / 2
HALF_FIELD = 40.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.162, None),  # 1: stop
    (2.291, 0.234, (2.0303, 44.47)),
    (3.725, 0.047, None),
    (6.832, 0.597, (1.5294, 30.07)),
    (19.545, 0.039, None),  # 5
    (6.265, 0.222, (1.6339, 21)),
    (2.666, 0.213, None),
    (9.998, 0.429, (2.0691, 69.01)),
    (-21.105, 0.545, None),
    (-3.06, 0.464, (1.569, 56.18)),  # 10
    (-5.654, 0.341, None),
    (1.804, 0.915, (1.5186, 69.01)),
    (1.612686, 0.468, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.461, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.30697, -2.2316426e-02, -7.999664e-03, -1.6208554e-02, 1.3273273e-02, -8.768999e-03, 5.761436e-03, -1.170638e-03),
    3: (7.2969, -3.1674434e-02, -4.8347004e-02, 3.265114e-02, 3.102997e-03, -1.397291e-02, 3.911779e-03, -1.525644e-03),
    4: (10.427, 4.5273862e-02, -2.9455494e-02, 1.0652185e-02, 4.1595068e-02, -3.0576584e-02, -2.52163e-03, 7.87359e-04),
    5: (-487.18, -2.3727877e-02, 2.0033645e-02, -1.4516123e-01, 6.920452e-02, 1.453843e-02, -1.2435101e-02, 1.659874e-03),
    6: (1.6033, -1.1979612e-01, -3.395455e-03, -3.4699973e-02, -3.047773e-02, 8.8233154e-02, -3.1730738e-02, 1.141784e-03),
    7: (-10.128, -2.6084314e-02, 4.2716916e-02, -1.2040576e-01, 1.9776717e-01, -1.3178815e-01, 3.2006548e-02, 5.68035e-04),
    8: (-486.64, 4.120097e-03, -1.7760363e-02, 6.4611099e-02, -5.5686018e-02, -1.634841e-03, 2.525535e-02, -9.299127e-03),
    9: (-1611.1, 2.091398e-03, -7.4948812e-02, 1.2559634e-01, -9.7723428e-02, 4.2376925e-02, -6.801107e-03, -3.34751e-04),
    10: (-88.734, 1.4631972e-01, -2.8671456e-01, 3.9354218e-01, -4.3985108e-01, 3.0484721e-01, -1.1615789e-01, 1.7966162e-02),
    11: (-78.666, -8.951524e-02, 2.1097273e-01, -2.6345929e-01, 1.7415663e-01, -6.5286901e-02, 1.27e-02, -9.81e-04),
    12: (-25.159, -8.951524e-02, 3.0926918e-02, -3.107597e-03, 7.33111e-05, 4.62e-05, 1.39e-06, -1.34e-06),
    13: (-8.3363, -1.3786239e-01, 1.7202094e-02, -2.716467e-03, 1.80412e-04, 2.46e-06, -6.36e-07, 4.38e-09),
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
