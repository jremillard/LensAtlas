"""US11567296B2/embodiment-3: miniature camera lens, 4 elements, 2.683 mm, f/2.01. RayOptics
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
EPD = 2.683 / 2.01
HALF_FIELD = 39.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.135, None),  # 1: stop
    (1.367, 0.554, (1.5444, 55.82)),
    (5.877, 0.395, None),
    (-4.972, 0.329, (1.661, 20.53)),
    (8.427, 0.1, None),  # 5
    (-8.509, 0.811, (1.5444, 55.82)),
    (-0.688, 0.06, None),
    (3.088, 0.413, (1.5346, 55.69)),
    (0.615, 0.375, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.523, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.0409, 9.6256e-02, 3.0749e-01, -1.69e+00, 6.1703e+00, -1.9161e+01, 3.5489e+01, -2.6619e+01),
    3: (37.713, -1.4642e-01, 3.6009e-01, -2.7363e+00, 9.3108e+00, -2.1217e+01, 2.6666e+01, -1.4389e+01),
    4: (39.85, -3.6081e-01, 1.0537e-01, -1.7065e+00, 1.0564e+01, -3.1648e+01, 4.4795e+01, -2.2502e+01),
    5: (-258.92, -2.8975e-01, 3.9285e-01, -7.2105e-01, 1.5405e+00, -2.8428e+00, 2.972e+00, -1.1036e+00),
    6: (44.701, -2.2829e-02, -2.4956e-02, 5.1726e-01, -1.0965e+00, 1.0999e+00, -5.7376e-01, 1.2778e-01),
    7: (-3.9488, -4.1008e-01, 1.006e+00, -1.9422e+00, 2.4824e+00, -1.7017e+00, 5.7335e-01, -7.5131e-02),
    8: (-141.22, -1.3736e-01, -7.6177e-03, 9.1477e-02, -5.6685e-02, 1.6041e-02, -2.203e-03, 1.1183e-04),
    9: (-4.9791, -1.6565e-01, 1.2421e-01, -7.4134e-02, 3.0432e-02, -7.9012e-03, 1.1581e-03, -7.2234e-05),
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
