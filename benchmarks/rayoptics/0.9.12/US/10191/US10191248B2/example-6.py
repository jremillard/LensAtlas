"""US10191248B2/example-6: miniature camera lens, 7 elements, 7.05 mm, f/2.01. RayOptics 0.9.12.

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
EPD = 7.05 / 2.01
HALF_FIELD = 35.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.543, None),  # 1: stop
    (3.137, 0.974, (1.5438, 55.57)),
    (-304.981, 0.025, None),
    (4.311, 0.333, (1.6391, 23.25)),
    (2.561, 1.037, None),  # 5
    (32.141, 0.464, (1.5348, 55.66)),
    (-56.524, 0.025, None),
    (-312.099, 0.938, (1.5348, 55.66)),
    (134.541, 0.595, None),
    (200.0, 0.708, (1.5348, 55.66)),  # 10
    (-3.532, 0.025, None),
    (-16.516, 1.218, (1.6142, 25.58)),
    (60.969, 0.761, None),
    (-36.624, 0.651, (1.5348, 55.66)),
    (3.386, 0.34, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.601, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.961e-03, -5.326e-04, 3.341e-04, -4.656e-05, 0.0, 0.0, 0.0),
    3: (0.0, 4.675e-03, 1.912e-03, -8.674e-04, 6.886e-05, 0.0, 0.0, 0.0),
    4: (0.0, -2.514e-02, 1.154e-02, -3.234e-03, 3.084e-04, 0.0, 0.0, 0.0),
    5: (0.0, -3.275e-02, 1.244e-02, -3.247e-03, 3.823e-04, 0.0, 0.0, 0.0),
    6: (0.0, -5.063e-03, -2.029e-03, 2.071e-04, -6.583e-05, 0.0, 0.0, 0.0),
    7: (0.0, -3.506e-03, -2.38e-03, 1.621e-04, -2.418e-05, 0.0, 0.0, 0.0),
    8: (0.0, -6.421e-03, -1.911e-04, 4.698e-05, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.295e-02, -4.765e-04, -2.737e-05, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -1.118e-02, 2.866e-03, -9.384e-04, 6.259e-05, 0.0, 0.0, 0.0),
    11: (-3.168, 1.642e-03, 1.672e-03, -6.246e-04, 4.798e-05, 0.0, 0.0, 0.0),
    12: (0.0, 5.036e-03, -5.603e-04, -9.471e-04, 3.025e-04, -4.211e-05, 2.131e-06, 0.0),
    13: (0.0, 5.811e-03, -4.154e-03, 8.805e-04, -1.129e-04, 8.777e-06, -3.859e-07, 7.448e-09),
    14: (0.0, -2.504e-02, 9.899e-04, 3.887e-04, -5.23e-05, 2.665e-06, -5.665e-08, 3.334e-10),
    15: (-5.344, -2.118e-02, 2.712e-03, -2.426e-04, 1.43e-05, -4.662e-07, 6.201e-09, 0.0),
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
