"""US11947079B2/embodiment-2: miniature camera lens, 5 elements, 3.259 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.259 / 2.4
HALF_FIELD = 44.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.032, None),  # 1: stop
    (2.541, 1.069, (1.5444, 55.82)),
    (59.658, 0.103, None),
    (4.084, 0.213, (1.67, 19.39)),
    (9.725, 0.275, None),  # 5
    (-5.92, 0.23, (1.661, 20.53)),
    (4.508, 0.219, None),
    (2.255, 0.705, (1.5444, 55.82)),
    (-1.514, 0.276, None),
    (-48.654, 0.383, (1.5346, 55.69)),  # 10
    (1.046, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-19.941, 8.1104e-02, 4.6605e-01, -7.1599e+00, 4.8767e+01, -2.0461e+02, 5.4322e+02, -8.8892e+02, 8.1889e+02, -3.2526e+02),
    3: (-46.231, -4.1505e-01, 5.0242e-01, -3.5989e+00, 1.7261e+01, -4.396e+01, 6.7941e+01, -6.4985e+01, 3.5594e+01, -8.5606e+00),
    4: (-23.752, -1.2237e-01, -4.8597e-01, -1.8346e+00, 1.1118e+01, -1.7606e+01, 7.7435e+00, 8.1775e+00, -1.0425e+01, 3.3362e+00),
    5: (-55.007, 3.155e-01, -9.3435e-01, -2.3599e-01, 6.0806e+00, -1.3702e+01, 1.5604e+01, -1.0217e+01, 3.7204e+00, -6.0034e-01),
    6: (-2.7157, 1.3715e-01, -3.0189e-01, 1.0303e+00, -2.4236e+00, 3.3129e+00, -2.6602e+00, 1.0991e+00, -1.1859e-01, -4.555e-02),
    7: (-2.3838, -2.417e-01, 2.2346e-01, -2.4444e-02, -3.2622e-01, 7.0089e-01, -8.887e-01, 6.8521e-01, -2.9252e-01, 5.318e-02),
    8: (-29.482, 1.5286e-01, -2.4833e-01, 2.0648e-01, -5.2953e-02, -7.3112e-02, 8.7579e-02, -4.4675e-02, 1.137e-02, -1.1478e-03),
    9: (-0.73206, 3.6896e-01, -1.9519e-01, -9.8324e-02, 2.6965e-01, -2.0976e-01, 8.3889e-02, -1.8536e-02, 2.1526e-03, -1.0298e-04),
    10: (62.942, 8.8386e-03, -2.8832e-01, 2.6954e-01, -1.2764e-01, 3.8123e-02, -7.1537e-03, 7.2571e-04, -2.1235e-05, -1.3827e-06),
    11: (-2.8114, -2.0602e-01, 1.3402e-01, -7.1728e-02, 3.0339e-02, -9.4267e-03, 1.9833e-03, -2.6083e-04, 1.9117e-05, -5.9253e-07),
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
