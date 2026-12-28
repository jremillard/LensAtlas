"""US12158562B2/example-1: miniature camera lens, 6 elements, 6.66 mm, f/1.88. RayOptics 0.9.12.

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
EPD = 6.66 / 1.88
HALF_FIELD = 42.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.7053, None),  # 1: stop
    (2.5206, 0.9859, (1.535, 55.69)),
    (9.6455, 0.0781, None),
    (8.2886, 0.3091, (1.671, 19.24)),
    (4.9528, 0.5817, None),  # 5
    (20.881, 0.5752, (1.614, 25.59)),
    (33.5986, 0.4065, None),
    (0.0, 0.3902, (1.671, 19.24)),
    (0.0, 0.2027, None),
    (-17.4616, 0.5892, (1.535, 55.69)),  # 10
    (67.6277, 0.3929, None),
    (2.9222, 0.6341, (1.535, 55.69)),
    (12.6537, 0.7929, None),
    (-1936.774, 0.7421, (1.535, 55.69)),
    (2.7652, 0.5, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.5354, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.06825494, -3.666225e-03, 1.293219e-02, -1.648789e-02, 1.293742e-02, -6.473512e-03, 2.107314e-03, -4.346256e-04, 5.17398e-05, -2.758615e-06),
    3: (3.70102, -2.982146e-02, 1.47601e-02, 2.313426e-03, -6.895891e-03, 4.02868e-03, -1.238069e-03, 2.201965e-04, -2.208735e-05, 1.011887e-06),
    4: (5.366851, -4.689576e-02, 4.052261e-02, -2.710583e-02, 2.009036e-02, -1.310357e-02, 5.933147e-03, -1.646974e-03, 2.529019e-04, -1.641826e-05),
    5: (-16.0925, -1.279322e-03, 9.250885e-03, 1.340434e-02, -3.718059e-02, 4.420092e-02, -3.002339e-02, 1.201477e-02, -2.637199e-03, 2.486972e-04),
    6: (0.0, -1.423798e-02, -1.355486e-02, 1.30679e-02, 3.382566e-04, -1.329402e-02, 1.248362e-02, -5.394638e-03, 1.156903e-03, -9.651455e-05),
    7: (0.0, -2.414228e-02, 1.954532e-02, -4.250797e-02, 4.547569e-02, -2.839978e-02, 1.028925e-02, -2.017208e-03, 1.657829e-04, 5.743535e-07),
    8: (-1.097418, 1.658572e-02, -8.157106e-02, 9.471036e-02, -7.354169e-02, 3.830973e-02, -1.336957e-02, 2.986841e-03, -3.843074e-04, 2.133908e-05),
    9: (-0.9216925, 3.650677e-02, -6.650039e-02, 4.541327e-02, -1.973301e-02, 5.601128e-03, -1.000956e-03, 1.044017e-04, -5.426541e-06, 8.916627e-08),
    10: (20.21054, 1.159064e-02, -2.243617e-02, 1.009628e-02, -2.253857e-03, 2.970727e-04, -2.401095e-05, 1.16651e-06, -3.156313e-08, 3.760948e-10),
    11: (-68.60556, -6.983476e-02, 2.172579e-02, -6.118834e-03, 1.680203e-03, -3.068018e-04, 3.356234e-05, -2.138193e-06, 7.345281e-08, -1.055786e-09),
    12: (-1.015902, -2.702225e-02, 1.737395e-03, -1.082135e-03, 2.473872e-04, -2.463149e-05, 1.268286e-06, -3.39302e-08, 4.094583e-10, -1.33154e-12),
    13: (-11.7168, 3.348888e-02, -1.382476e-02, 2.419161e-03, -2.592724e-04, 1.813202e-05, -8.040452e-07, 2.025767e-08, -2.137395e-10, -1.843651e-13),
    14: (0.0, -6.818329e-02, 2.166775e-02, -3.801811e-03, 4.257388e-04, -3.142442e-05, 1.523783e-06, -4.674695e-08, 8.224591e-10, -6.315137e-12),
    15: (-8.069369, -3.550945e-02, 9.528515e-03, -1.728545e-03, 2.036269e-04, -1.560183e-05, 7.657107e-07, -2.305673e-08, 3.861347e-10, -2.745491e-12),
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
