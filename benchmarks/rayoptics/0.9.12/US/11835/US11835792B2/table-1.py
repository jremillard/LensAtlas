"""US11835792B2/table-1: miniature camera lens, 5 elements, 3.74 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 3.74 / 2.25
HALF_FIELD = 39.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.258, None),  # 1: stop
    (1.278, 0.539, (1.5444, 55.82)),
    (3.603, 0.1, None),
    (16.449, 0.2, (1.67, 19.39)),
    (4.756, 0.251, None),  # 5
    (-24.826, 0.339, (1.6501, 21.44)),
    (-9.416, 0.696, None),
    (4.418, 0.418, (1.64, 23.54)),
    (2.525, 0.218, None),
    (1.377, 0.595, (1.5444, 55.82)),  # 10
    (1.33, 0.25, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.613, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1978, -9.0161e-04, 1.5102e-01, -1.3859e+00, 7.0323e+00, -2.1847e+01, 4.1747e+01, -4.8298e+01, 3.0924e+01, -8.4465e+00),
    3: (-36.8, -3.9886e-02, -9.1692e-02, 3.379e-01, -1.3737e+00, 5.4371e+00, -1.3434e+01, 1.8059e+01, -1.2613e+01, 3.6484e+00),
    4: (-81.24, -1.397e-01, 3.1923e-01, 5.8395e-01, -2.6607e+00, 6.0133e+00, -8.7926e+00, 7.411e+00, -2.7863e+00, 3.0563e-01),
    5: (-48.794, 1.0711e-02, 4.8006e-01, -1.635e+00, 1.5202e+01, -7.8353e+01, 2.3566e+02, -4.158e+02, 3.995e+02, -1.6024e+02),
    6: (-20.744, -1.9069e-01, -5.5423e-02, 9.4675e-01, -5.6357e+00, 1.9292e+01, -3.9582e+01, 4.722e+01, -3.0371e+01, 8.3544e+00),
    7: (20.739, -1.3244e-01, 1.3969e-02, -1.0213e-01, 9.4193e-01, -3.6825e+00, 7.9118e+00, -9.6228e+00, 6.2164e+00, -1.6576e+00),
    8: (-99.0, 1.0395e-01, -2.762e-01, 4.5449e-01, -6.1759e-01, 5.535e-01, -3.1088e-01, 1.0419e-01, -1.8814e-02, 1.3966e-03),
    9: (-32.012, -3.2071e-02, 9.7452e-02, -1.4805e-01, 1.0717e-01, -4.6201e-02, 1.2398e-02, -2.0313e-03, 1.8847e-04, -7.7626e-06),
    10: (-6.4459, -2.2134e-01, 1.2335e-01, -6.0639e-02, 2.3403e-02, -5.876e-03, 9.1677e-04, -8.5964e-05, 4.4233e-06, -9.5551e-08),
    11: (-2.4405, -2.1438e-01, 1.2809e-01, -6.0774e-02, 1.9229e-02, -3.9559e-03, 5.2212e-04, -4.2258e-05, 1.8909e-06, -3.5512e-08),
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
