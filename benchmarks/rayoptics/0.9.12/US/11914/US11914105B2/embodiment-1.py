"""US11914105B2/embodiment-1: miniature camera lens, 5 elements, 2.75 mm, f/2.02. RayOptics 0.9.12.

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
EPD = 2.75 / 2.02
HALF_FIELD = 39.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.117, None),  # 1: stop
    (1.392, 0.521, (1.545, 55.81)),
    (5.048, 0.254, None),
    (3.033, 0.235, (1.661, 20.53)),
    (2.434, 0.187, None),  # 5
    (-2.729, 0.229, (1.661, 20.53)),
    (-6.0, 0.026, None),
    (31.755, 0.707, (1.545, 55.81)),
    (-0.883, 0.141, None),
    (2.412, 0.332, (1.545, 55.81)),  # 10
    (0.653, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.344, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.1822, -5.8364e-02, -1.3104e+00, 2.0212e+01, -1.6787e+02, 7.9881e+02, -2.2906e+03, 3.907e+03, -3.6544e+03, 1.4434e+03),
    3: (-23.972, -1.5904e-01, 2.0922e-01, -2.5307e+00, 7.7218e+00, -4.426e+00, -4.1828e+01, 1.2662e+02, -1.4681e+02, 6.2979e+01),
    4: (-34.54, -8.59e-02, -2.1394e+00, 1.3833e+01, -7.4214e+01, 2.4931e+02, -5.112e+02, 6.3884e+02, -4.4692e+02, 1.3349e+02),
    5: (-68.311, 5.2801e-01, -3.6889e+00, 1.4918e+01, -4.7028e+01, 9.938e+01, -1.1614e+02, 4.9595e+01, 2.4278e+01, -2.2153e+01),
    6: (3.6985, 1.3667e-01, 4.7847e-01, -8.3367e+00, 5.0734e+01, -1.5977e+02, 2.9967e+02, -3.3937e+02, 2.132e+02, -5.6614e+01),
    7: (6.9834, 5.5977e-01, -3.3884e+00, 6.8955e+00, -1.0867e+00, -1.6089e+01, 2.8468e+01, -2.4021e+01, 1.0879e+01, -2.1508e+00),
    8: (47.202, 6.7025e-01, -3.4995e+00, 7.1386e+00, -5.0358e+00, -5.5006e+00, 1.5293e+01, -1.4504e+01, 6.7387e+00, -1.2869e+00),
    9: (-0.96414, 3.8244e-01, 2.9295e-02, -1.8926e+00, 5.055e+00, -7.3599e+00, 6.7501e+00, -3.768e+00, 1.1484e+00, -1.4553e-01),
    10: (-86.883, -3.0915e-01, 9.8576e-02, -8.6131e-02, 2.1189e-01, -1.9013e-01, 8.8674e-02, -2.3928e-02, 3.5903e-03, -2.3332e-04),
    11: (-4.8621, -2.7439e-01, 2.6161e-01, -2.1593e-01, 1.3999e-01, -6.8741e-02, 2.4275e-02, -5.7143e-03, 7.885e-04, -4.7436e-05),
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
