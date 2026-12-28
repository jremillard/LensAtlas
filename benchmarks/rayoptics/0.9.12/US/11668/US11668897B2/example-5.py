"""US11668897B2/example-5: miniature camera lens, 5 elements, 6.65 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 6.65 / 2.4
HALF_FIELD = 17.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.7053, None),  # 1: stop
    (1.5967, 1.2496, (1.553, 71.68)),
    (33.3277, 0.2521, None),
    (6.0623, 0.2477, (1.661, 20.37)),
    (2.1728, 0.2488, None),  # 5
    (0.0, 0.1074, None),
    (-4.6767, 0.2954, (1.544, 55.93)),
    (39.9121, 1.5394, None),
    (-3.0975, 0.5562, (1.671, 19.24)),
    (-1.6769, 0.05, None),  # 10
    (-1.4263, 0.4622, (1.544, 55.93)),
    (-2.7505, 0.3378, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.3531, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2993287, 6.259075e-03, 1.174577e-04, 3.0622e-03, -2.99347e-03, 3.053835e-03, -1.578821e-03, 3.869714e-04),
    3: (772.9032, 2.524343e-02, -2.649986e-02, 2.286253e-02, 1.514331e-02, -4.287403e-02, 3.212661e-02, -8.721007e-03),
    4: (30.04544, 6.142613e-02, -2.125678e-01, 6.390484e-01, -1.093924e+00, 1.132286e+00, -6.532461e-01, 1.440913e-01),
    5: (-6.022994, 1.959549e-01, -1.608282e-01, 7.269702e-01, -8.59385e-01, 7.220313e-01, 0.0, 0.0),
    7: (17.01593, 1.972495e-01, -3.070258e-01, 1.398008e+00, -3.625653e+00, 5.874732e+00, -5.108716e+00, 1.940676e+00),
    8: (15.37042, 1.963711e-01, -1.952209e-01, 7.963674e-01, -2.282754e+00, 3.745727e+00, -3.360381e+00, 1.253868e+00),
    9: (3.416329, 3.475315e-03, -2.582578e-02, 3.29994e-02, -8.884073e-02, 9.145893e-02, -4.081038e-02, 7.029621e-03),
    10: (-0.06036756, 1.310022e-01, -1.694098e-01, 1.464962e-01, -1.028146e-01, 5.426354e-02, -1.763465e-02, 2.513548e-03),
    11: (-1.593132, 1.658169e-01, -2.381306e-01, 2.318782e-01, -1.195523e-01, 3.20153e-02, -4.176443e-03, 2.062422e-04),
    12: (-5.145115, -1.576763e-02, -2.371508e-02, 4.564066e-02, -2.677545e-02, 7.494052e-03, -1.09475e-03, 6.868743e-05),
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
