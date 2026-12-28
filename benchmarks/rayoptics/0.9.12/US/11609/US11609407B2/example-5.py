"""US11609407B2/example-5: miniature camera lens, 5 elements, 7.2 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 7.2 / 2.4
HALF_FIELD = 16.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.7367, None),  # 1: stop
    (1.6326, 1.0974, (1.544, 56.44)),
    (-48.6508, 0.205, None),
    (22.5536, 0.2496, (1.671, 19.24)),
    (3.7549, 0.5, None),  # 5
    (-4.3075, 0.2979, (1.614, 25.59)),
    (42.8455, 1.6213, None),
    (-2.241, 0.25, (1.544, 56.44)),
    (165.3714, 0.05, None),
    (49.8108, 0.8927, (1.671, 19.24)),  # 10
    (-4.1347, 0.2, None),
    (0.0, 0.11, (1.517, 64.17)),
    (0.0, 0.5257, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1404541, -1.203901e-02, 7.918856e-02, -2.553516e-01, 4.675312e-01, -5.233542e-01, 3.633341e-01, -1.527004e-01, 3.550857e-02, -3.517238e-03),
    3: (0.0, 3.394558e-02, 5.007861e-02, -4.165866e-01, 9.623321e-01, -1.232269e+00, 9.51413e-01, -4.407782e-01, 1.131481e-01, -1.240644e-02),
    4: (264.1489, 7.371014e-02, 4.707908e-01, -3.471478e+00, 1.069653e+01, -1.936586e+01, 2.159841e+01, -1.456078e+01, 5.450707e+00, -8.716155e-01),
    5: (1.564142, -2.513409e-02, 1.891094e+00, -1.241728e+01, 4.446775e+01, -9.843845e+01, 1.368194e+02, -1.163017e+02, 5.536365e+01, -1.133963e+01),
    6: (-0.9950852, 3.367861e-01, -1.967334e+00, 1.279863e+01, -5.698635e+01, 1.617984e+02, -2.94246e+02, 3.308428e+02, -2.084806e+02, 5.585444e+01),
    7: (0.0, 5.242605e-01, -5.439702e+00, 5.23342e+01, -3.076243e+02, 1.12426e+03, -2.563585e+03, 3.527459e+03, -2.660583e+03, 8.355021e+02),
    8: (0.0, 6.090194e-02, -2.937105e-01, 1.612716e-01, 1.367569e+00, -3.860242e+00, 4.771726e+00, -3.153347e+00, 1.0792e+00, -1.495e-01),
    9: (0.0, 2.142377e-01, -9.711624e-01, 1.47736e+00, -9.1522e-01, -1.310929e-01, 5.245585e-01, -3.058168e-01, 7.684529e-02, -7.25e-03),
    10: (0.0, 1.027797e-01, -4.437229e-01, 5.024013e-01, -1.100272e-02, -4.846704e-01, 4.760663e-01, -2.11672e-01, 4.635806e-02, -4.044044e-03),
    11: (0.0, -2.788012e-02, -7.761265e-03, 4.812177e-02, -8.137479e-02, 7.461064e-02, -4.051055e-02, 1.296352e-02, -2.197069e-03, 1.553382e-04),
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
