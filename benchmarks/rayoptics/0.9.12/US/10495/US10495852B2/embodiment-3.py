"""US10495852B2/embodiment-3: miniature camera lens, 6 elements, 4.257 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.257 / 2.2
HALF_FIELD = 42.26

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.17, None),  # 1: stop
    (1.964, 0.474, (1.5449, 55.93)),
    (7.587, 0.039, None),
    (7.933, 0.215, (1.6613, 20.37)),
    (5.309, 0.552, None),  # 5
    (-5.037, 0.21, (1.6713, 19.24)),
    (-475.516, 0.024, None),
    (4.552, 0.305, (1.8014, 45.45)),
    (11.012, 0.695, None),
    (40.95, 0.612, (1.741, 52.64)),  # 10
    (-2.969, 1.047, None),
    (-2.144, 0.25, (1.5352, 56.09)),
    (6.689, 0.171, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.053687, -6.4092e-03, -1.3749e-02, -1.699e-03, -2.8865e-02, -1.8632e-02, 3.0831e-02, -1.1318e-02),
    3: (10.071, -8.8529e-02, 3.2058e-03, 6.1402e-03, -5.4875e-03, -3.8065e-03, -3.1571e-03, 1.6312e-04),
    4: (-49.678, -3.6114e-02, 4.5196e-02, 3.4871e-02, 2.7061e-03, -7.9802e-03, -5.498e-03, 2.1264e-03),
    5: (0.0, 1.2418e-02, 2.9753e-02, 1.5909e-02, -3.6506e-03, -5.1528e-05, 7.0234e-04, -2.1756e-03),
    6: (10.815, -4.2243e-02, -4.0424e-02, 5.2953e-03, 1.7416e-02, -1.2094e-02, -1.247e-02, 1.4124e-02),
    7: (0.0, -8.7205e-02, 1.4534e-02, 1.1419e-02, -1.3635e-02, 7.2559e-03, -2.8117e-03, 1.6348e-03),
    8: (-0.013471, -9.4627e-02, 4.4071e-02, -4.6383e-03, -1.0129e-03, 4.1889e-04, 1.5045e-04, -9.2761e-05),
    9: (-9.2577, -5.0744e-02, 8.5464e-03, 7.0774e-04, 2.8959e-03, -5.6227e-04, 7.5398e-05, -6.1969e-05),
    10: (65.036, -8.7078e-03, 5.5634e-03, -3.0222e-03, 3.8552e-04, 1.4e-05, 1.7819e-06, -8.8015e-07),
    11: (-0.18313, 1.444e-02, 5.1986e-03, -1.8712e-03, 2.5339e-04, -6.8177e-06, -8.9704e-07, 2.6158e-08),
    12: (-2.6183, -4.507e-02, 7.5036e-03, 1.0661e-04, -6.3773e-05, -5.3059e-06, 1.3456e-06, -5.5252e-08),
    13: (3.4198, -3.8349e-02, 4.0567e-03, -1.9956e-04, 5.5546e-06, -5.262e-06, 7.8321e-07, -3.6438e-08),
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
