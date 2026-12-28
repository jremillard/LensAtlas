"""US11262534B2/embodiment-1: miniature camera lens, 6 elements, 3.575 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.575 / 2.4
HALF_FIELD = 41.545

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (19.129, 0.25, (1.5439, 55.95)),
    (1947.108, 0.03, None),
    (1.565, 0.41, (1.5439, 55.95)),
    (2.757, 0.108, None),  # 5
    (-9.587, 0.668, (1.5439, 55.95)),
    (-1.245, 0.145, None),
    (-1.292, 0.298, (1.6713, 19.24)),
    (-10.51, 0.13, None),
    (11.832, 0.656, (1.6613, 20.37)),  # 10
    (-2.202, 0.525, None),
    (4.212, 0.302, (1.615, 25.92)),
    (1.201, 0.256, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.85, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-4.0, 1.7958e-01, 7.208e-02, -9.7972e-02, -1.1831e-01, 5.2831e-01, 2.6641e-01, -8.2431e-01, 0.0, 0.0),
    3: (0.0, 2.127e-01, 2.334e-01, -3.9838e-01, 7.3417e-01, -9.5189e-03, -3.8213e-04, -1.0794e-03, 0.0, 0.0),
    4: (0.0, -1.5691e-01, 7.9583e-02, -2.0797e-01, -5.4598e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -4.0757e-01, 7.9836e-02, -1.2195e+00, 2.4223e+00, -1.2663e+00, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -2.0052e-01, 1.128e-02, -5.1463e-01, 1.1564e+00, 4.0506e-01, -9.023e-01, 0.0, 0.0, 0.0),
    7: (-0.78362, 2.8919e-01, -8.9534e-01, 2.731e+00, -4.6034e+00, 3.3886e+00, -8.4643e-01, 0.0, 0.0, 0.0),
    8: (0.28379, 5.4251e-01, -2.039e+00, 6.4946e+00, -1.1098e+01, 9.1197e+00, -2.8121e+00, 0.0, 0.0, 0.0),
    9: (0.0, 2.7836e-01, -2.1513e+00, 5.0162e+00, -5.7447e+00, 3.096e+00, -4.28e-01, -1.1477e-01, 0.0, 0.0),
    10: (0.0, 2.6558e-01, -1.4142e+00, 2.0931e+00, -1.6106e+00, 1.4123e+00, -2.0478e+00, 1.9291e+00, -8.7162e-01, 1.4797e-01),
    11: (0.86336, 2.4187e-01, -2.6274e-01, -2.2151e-01, 8.6839e-01, -9.0128e-01, 4.8266e-01, -1.4441e-01, 2.2591e-02, -1.393e-03),
    12: (0.0, -3.3599e-01, 6.7429e-02, -3.2811e-01, 7.562e-01, -7.407e-01, 3.9739e-01, -1.2208e-01, 2.0188e-02, -1.3976e-03),
    13: (-3.4283, -3.1995e-01, 1.825e-01, -6.7206e-02, 1.8808e-02, -5.5368e-03, 1.6819e-03, -3.7038e-04, 4.5776e-05, -2.3346e-06),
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
