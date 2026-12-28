"""US11435555B2/embodiment-3: miniature camera lens, 5 elements, 4.887 mm, f/1.51. RayOptics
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
EPD = 4.887 / 1.51
HALF_FIELD = 22.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.802, None),  # 1: stop
    (1.95, 1.162, (1.545, 55.81)),
    (-12.616, 0.164, None),
    (2.52, 0.262, (1.67, 19.39)),
    (1.322, 1.175, None),  # 5
    (-16.504, 0.744, (1.545, 55.81)),
    (-1.144, 0.03, None),
    (-1.585, 0.749, (1.67, 19.39)),
    (-2.834, 0.493, None),
    (-2.661, 0.287, (1.545, 55.81)),  # 10
    (4.041, 0.25, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1557, 1.4177e-03, -7.1798e-04, 1.1153e-03, -1.1425e-03, 7.1047e-04, -2.6474e-04, 4.5301e-05, -1.7688e-07, -8.4003e-07),
    3: (-99.0, -2.7328e-02, 8.9462e-02, -1.3857e-01, 1.4242e-01, -9.9511e-02, 4.638e-02, -1.3756e-02, 2.3436e-03, -1.7437e-04),
    4: (-10.314, -1.1525e-01, 1.8561e-01, -2.1511e-01, 1.9e-01, -1.2185e-01, 5.5655e-02, -1.742e-02, 3.4207e-03, -3.1974e-04),
    5: (-3.4326, -3.8714e-02, 1.2594e-01, -5.7228e-02, -1.3846e-01, 4.188e-01, -5.4323e-01, 4.0669e-01, -1.6894e-01, 3.0767e-02),
    6: (99.0, -3.0311e-02, 5.4002e-02, -1.7115e-01, 3.327e-01, -3.9468e-01, 2.9166e-01, -1.3036e-01, 3.2288e-02, -3.3957e-03),
    7: (-13.852, 2.6788e-01, -1.0751e+00, 1.8764e+00, -2.1093e+00, 1.6322e+00, -8.7076e-01, 3.0675e-01, -6.408e-02, 5.9632e-03),
    8: (-28.671, 3.2405e-01, -1.1118e+00, 1.8819e+00, -2.1722e+00, 1.7626e+00, -9.9334e-01, 3.6892e-01, -8.0803e-02, 7.8498e-03),
    9: (-6.4068, 5.6447e-02, -1.4291e-01, 1.1749e-01, -6.8022e-02, 3.1638e-02, -1.2577e-02, 3.8726e-03, -7.5813e-04, 6.7608e-05),
    10: (-1.5889, 9.4722e-02, -2.5418e-01, 2.8687e-01, -1.9084e-01, 8.4061e-02, -2.5026e-02, 4.8419e-03, -5.444e-04, 2.6719e-05),
    11: (-16.547, 1.0857e-02, -1.0989e-01, 1.298e-01, -8.4164e-02, 3.4686e-02, -9.3272e-03, 1.583e-03, -1.5368e-04, 6.5252e-06),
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
