"""US9678306B2/example-1: miniature camera lens, 5 elements, 3.17 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.17 / 2.2
HALF_FIELD = 35.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.293, 0.446, (1.544, 55.57)),
    (20.487, 0.058, None),
    (6.832, 0.19, (1.635, 23.97)),
    (1.691, 0.225, None),  # 5
    (1.733, 0.21, (1.535, 56.16)),
    (2.201, 0.166, None),
    (0.0, 0.261, (1.535, 56.16)),
    (0.0, 0.224, None),
    (-3.429, 0.38, (1.544, 55.57)),  # 10
    (-0.843, 0.317, None),
    (-6.902, 0.234, (1.535, 56.16)),
    (1.094, 0.27, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.561, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.8561, -4.781e-02, 9.036e-02, -8.704e-01, 1.169e+00, 9.202e-01, -2.958e+00),
    3: (0.0, -2.373e-01, 2.062e+00, -8.047e+00, 1.786e+01, -2.561e+01, 1.558e+01),
    4: (0.0, -5.308e-01, 3.721e+00, -1.223e+01, 2.432e+01, -3.291e+01, 2.091e+01),
    5: (-14.8, -1.112e-01, 1.585e+00, -3.991e+00, 6.174e+00, -6.985e+00, 4.524e+00),
    6: (0.0, -5.203e-01, 3.145e-01, -8.58e-01, 1.775e+00, -9.456e-01, 0.0),
    7: (0.0, -2.673e-01, -5.288e-02, -1.482e-01, 3.365e-01, 0.0, 0.0),
    8: (0.0, -3.453e-02, -2.718e-03, 3.834e-03, 0.0, 0.0, 0.0),
    9: (0.0, -6.055e-02, -7.635e-02, -1.785e-02, 7.015e-02, 0.0, 0.0),
    10: (0.0, 6.395e-02, -1.783e-02, -3.625e-02, -1.039e-01, 8.263e-02, 0.0),
    11: (-4.021, -1.608e-01, 3.151e-01, -1.893e-01, 9.446e-02, -5.784e-02, 1.662e-02),
    12: (0.0, -2.066e-01, 6.413e-02, 2.06e-02, -1.485e-02, 3.55e-03, -3.521e-04),
    13: (-8.842, -1.953e-01, 1.101e-01, -5.073e-02, 1.448e-02, -2.579e-03, 2.241e-04),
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
