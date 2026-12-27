"""US10663695B2/example-11: miniature camera lens, 5 elements, 3.36 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.36 / 1.9
HALF_FIELD = 40.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3792, None),  # 1: stop
    (1.2242, 0.5914, (1.497, 81.55)),
    (3.2654, 0.1744, None),
    (4.5104, 0.22, (1.65, 21.54)),
    (3.2913, 0.2377, None),  # 5
    (11.4566, 0.3561, (1.535, 55.66)),
    (-20.5659, 0.2138, None),
    (-1.8909, 0.35, (1.535, 55.66)),
    (-0.994, 0.02, None),
    (0.0, 0.275, (1.65, 21.54)),  # 10
    (0.0, 0.1382, None),
    (-8.9115, 0.45, (1.535, 55.66)),
    (1.4807, 0.1508, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.6172, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.853323e-03, 9.72283e-03, -1.741557e-02, 7.896126e-02, -8.265374e-02, 4.084531e-02, 0.0),
    3: (0.0, -6.542153e-02, 1.115535e-01, -4.093871e-01, 9.059203e-01, -1.047643e+00, 4.400629e-01, 0.0),
    4: (0.0, -2.346937e-01, 4.000772e-01, -1.425189e+00, 3.460904e+00, -4.179792e+00, 1.919045e+00, 0.0),
    5: (0.0, -1.445645e-01, 1.88526e-01, -5.925904e-01, 2.526849e+00, -4.030044e+00, 2.493209e+00, 0.0),
    6: (0.0, -1.056966e-01, -3.779418e-01, 1.20438e+00, -2.751107e+00, 3.544737e+00, -1.713108e+00, 0.0),
    7: (0.0, -9.367614e-02, 1.686798e-01, -8.543157e-01, 1.24495e+00, -1.452755e+00, 1.389702e+00, -5.285055e-01),
    8: (0.0, -2.908666e-03, 1.042669e+00, -2.1363e+00, 1.771914e+00, -6.770531e-01, 1.077886e-01, -4.022856e-03),
    9: (-3.0, 6.878398e-02, 1.825134e-01, -1.721635e-01, -7.70291e-03, 6.895284e-02, -3.043831e-02, 3.995977e-03),
    10: (0.0, 2.449628e-01, -5.556753e-01, 3.287377e-01, -9.215944e-02, 3.137494e-02, -1.227632e-02, 1.864776e-03),
    11: (0.0, 2.164858e-01, -4.458299e-01, 2.712478e-01, -7.211561e-02, 7.372614e-03, 1.476141e-04, -5.108027e-05),
    12: (0.0, -9.559675e-02, -3.573676e-02, 8.617697e-02, -4.258342e-02, 9.839882e-03, -1.116036e-03, 4.985992e-05),
    13: (-11.0, -1.230986e-01, 5.582625e-02, -1.146591e-02, -1.115224e-03, 8.189923e-04, -1.158143e-04, 5.325158e-06),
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
