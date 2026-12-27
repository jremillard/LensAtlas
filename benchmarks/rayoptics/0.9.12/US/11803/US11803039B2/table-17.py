"""US11803039B2/table-17: wide-angle lens, 6 elements, 2.347 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 2.347 / 2.04
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -2.157, None),  # 1: stop
    (-3.719, 0.587, (1.5444, 55.82)),
    (69.794, 1.044, None),
    (1.918, 0.495, (1.5444, 55.82)),
    (50.283, 0.29, None),  # 5
    (-33.707, 0.468, (1.5267, 76.6)),
    (-4.687, 0.157, None),
    (10.558, 0.268, (1.67, 19.39)),
    (4.28, 0.213, None),
    (-7.604, 1.142, (1.5444, 55.82)),  # 10
    (-0.773, 0.05, None),
    (3.851, 0.525, (1.6153, 25.94)),
    (0.781, 0.738, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.353, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-30.351, 7.3023e-02, -2.8093e-02, 9.8547e-03, -2.5012e-03, 4.1661e-04, -3.8995e-05, 6.978e-07, 1.9363e-07, -1.192e-08),
    3: (0.0, 1.9127e-01, -1.3771e-01, 2.0628e-01, -2.7213e-01, 2.665e-01, -1.7238e-01, 6.9535e-02, -1.5761e-02, 1.5112e-03),
    4: (-0.79791, 4.7188e-02, -3.4172e-02, 2.4496e-02, 7.7836e-01, -3.9677e+00, 9.0851e+00, -1.126e+01, 7.2794e+00, -1.9455e+00),
    5: (-61.047, 1.5409e-02, -2.3736e-01, 2.243e+00, -1.3382e+01, 4.9474e+01, -1.1559e+02, 1.6508e+02, -1.3142e+02, 4.4592e+01),
    6: (0.0, -4.9108e-02, 1.0576e-01, -1.529e+00, 7.5059e+00, -2.3684e+01, 4.5965e+01, -5.3096e+01, 3.1481e+01, -6.5593e+00),
    7: (-0.15878, -9.8232e-02, -7.6435e-01, 5.3422e+00, -2.2674e+01, 5.9819e+01, -9.999e+01, 1.0246e+02, -5.8882e+01, 1.4564e+01),
    8: (0.0, -3.1889e-01, 2.3329e-01, -1.6578e+00, 6.69e+00, -1.6353e+01, 2.4866e+01, -2.2882e+01, 1.1507e+01, -2.3982e+00),
    9: (-98.55, -3.384e-02, -2.0006e-01, 3.9649e-01, -4.8058e-01, 4.3824e-01, -2.8694e-01, 1.2275e-01, -3.0029e-02, 3.1507e-03),
    10: (-14.522, -2.8291e-02, 6.6033e-02, -7.0711e-02, 4.9097e-02, -2.2178e-02, 6.8538e-03, -1.472e-03, 1.9434e-04, -1.1245e-05),
    11: (-3.5855, -1.4759e-01, 1.0129e-01, -5.3109e-02, 1.6972e-02, 5.0684e-03, -5.7361e-03, 1.7537e-03, -2.4029e-04, 1.2772e-05),
    12: (-0.035782, -1.126e-01, 3.6471e-02, -9.7231e-03, 2.2072e-03, -3.6885e-04, 4.1379e-05, -2.928e-06, 1.1801e-07, -2.0656e-09),
    13: (-5.1098, -5.1158e-02, 1.6437e-02, -4.3666e-03, 8.2516e-04, -1.0564e-04, 8.8705e-06, -4.6537e-07, 1.3917e-08, -1.8427e-10),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
