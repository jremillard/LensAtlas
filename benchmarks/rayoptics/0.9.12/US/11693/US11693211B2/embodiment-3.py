"""US11693211B2/embodiment-3: miniature camera lens, 5 elements, 3.792 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.792 / 2.2
HALF_FIELD = 39.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.261, None),  # 1: stop
    (1.293, 0.541, (1.5446, 56.04)),
    (22.753, 0.051, None),
    (12.548, 0.215, (1.6614, 20.41)),
    (2.627, 0.444, None),  # 5
    (-8.108, 0.244, (1.6614, 20.41)),
    (-8.927, 0.478, None),
    (-12.468, 0.596, (1.5446, 56.04)),
    (-1.257, 0.361, None),
    (-1.518, 0.279, (1.5444, 55.95)),  # 10
    (3.053, 0.4, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.382, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.38517, -1.6972e-02, 1.265e-01, -4.0167e-01, 6.8014e-01, -9.7225e-01, 7.8384e-01, -3.5007e-01),
    3: (90.011, -2.7127e-02, -2.2077e-01, 1.1309e+00, -3.0733e+00, 4.2097e+00, -3.2124e+00, 1.0923e+00),
    4: (59.033, 2.57e-02, 1.1455e-01, 1.0194e-01, -2.5828e-01, -3.7123e-01, 9.508e-01, -3.5001e-01),
    5: (9.2962, -7.0547e-02, 1.1925e+00, -6.2743e+00, 2.0963e+01, -4.1933e+01, 4.5851e+01, -2.1399e+01),
    6: (35.655, -2.5328e-01, 4.5497e-01, -3.4057e+00, 1.3097e+01, -2.5856e+01, 2.6243e+01, -1.0887e+01),
    7: (53.981, -2.0843e-01, -5.3239e-02, 4.0933e-01, -7.6489e-01, 1.0456e+00, -6.698e-01, 1.4298e-01),
    8: (25.149, -8.0853e-02, 6.1912e-02, -1.2982e-01, 1.3265e-01, -6.0942e-02, 1.3142e-02, -1.0905e-03),
    9: (-0.98815, 2.3952e-01, -2.2685e-01, 1.8183e-01, -9.205e-02, 2.7484e-02, -4.4513e-03, 2.9987e-04),
    10: (-10.902, -6.3171e-02, 3.0124e-02, -5.6924e-03, 7.8081e-04, -1.3853e-04, 1.954e-05, -1.1346e-06),
    11: (-15.143, -7.6926e-02, 3.5536e-02, -1.4818e-02, 3.7999e-03, -5.9588e-04, 5.4444e-05, -2.1826e-06),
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
