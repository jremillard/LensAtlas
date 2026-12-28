"""US10495848B2/embodiment-2: miniature camera lens, 6 elements, 3.976 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.976 / 1.8
HALF_FIELD = 41.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (2.746, 0.47, (1.544, 56.1)),
    (3.359, 0.105, None),
    (6.442, 0.408, (2.107569, 70)),
    (303.139, 0.144, None),  # 5
    (-4.941, 0.29, (1.615, 25.3)),
    (-2.666, 0.179, None),
    (-1.785, 0.247, (1.615, 25.3)),
    (-8.1, 0.105, None),
    (5.325, 0.572, (1.71, 59.79)),  # 10
    (-2.4, 0.735, None),
    (-2.533, 0.289, (1.526, 53.1)),
    (3.591576, 0.734, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.601, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.7415, 4.6745889e-02, -8.7694568e-02, 3.743955e-03, -5.013561e-03, 3.5296611e-02, -2.3190147e-02, -4.263537e-03),
    3: (6.0377, -1.6676959e-01, 2.1850738e-02, -5.1639598e-02, 7.90044e-03, 2.943906e-03, 5.88495e-04, -2.653314e-03),
    4: (21.463, -2.0813306e-01, 1.9743311e-02, 2.5299516e-02, -1.5937081e-02, 1.3140945e-02, -1.022851e-02, 2.437905e-03),
    5: (0.0, -7.9810033e-02, -1.4140545e-01, 1.6191925e-01, -5.4710112e-02, 2.445872e-03, -8.73089e-04, 5.21e-04),
    6: (-69.595, -3.5888491e-02, -1.8614217e-01, 1.3040363e-01, 1.46503e-04, -1.0980401e-02, -3.401539e-03, 1.462653e-03),
    7: (-2.1323, -3.1574214e-02, -6.9640161e-02, 8.4611922e-02, -1.9561826e-02, 2.22614e-03, -2.080748e-03, 3.95506e-04),
    8: (-0.29882, -5.056994e-03, 5.1547478e-02, 3.0913782e-02, -1.105068e-02, -4.602319e-03, 2.30189e-03, -1.84e-04),
    9: (20.512, -7.8396955e-02, 8.0305853e-02, -1.7918364e-02, -1.689262e-03, -8.88508e-04, 2.186982e-03, 1.99e-05),
    10: (10.91, -4.8234371e-02, 2.0942104e-02, -2.2038118e-02, 6.875643e-03, -1.08194e-03, -1.6e-04, -3.69165e-05),
    11: (-0.18758, 9.8094235e-02, -2.8585331e-02, 2.817057e-03, -1.36439e-05, -3.17274e-04, 4.17469e-05, 3.63e-05),
    12: (-0.25601, 9.8094235e-02, -5.4404259e-02, 2.4720551e-02, -7.155327e-03, 9.66985e-04, 1.62611e-04, -3.88e-05),
    13: (-0.76537, 3.1160067e-02, 6.679636e-03, -4.16642e-04, -4.32e-05, 1.12e-05, -8.4e-07, 1.03e-08),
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
