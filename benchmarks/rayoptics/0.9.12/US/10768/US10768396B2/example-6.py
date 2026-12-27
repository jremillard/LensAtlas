"""US10768396B2/example-6: wide-angle lens, 16 elements, 7.14 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 7.14 / 2.89
HALF_FIELD = 58.575

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.952, 2.3, (1.816, 46.62)),  # 1
    (24.01, 4.81, None),
    (27.936, 2.3, (1.7432, 49.34)),
    (12.194, 11.4, None),
    (-212.728, 1.4, (1.55332, 71.68)),  # 5
    (23.563, 3.56, None),
    (44.932, 4.6, (2.0033, 28.27)),
    (-127.953, 1.74, None),
    (-44.303, 1.4, (1.497, 81.61)),
    (85.783, 25.31, None),  # 10
    (49.119, 2.4, (1.80139, 45.45)),
    (-39.162, 3.08, None),
    (-42.17, 0.8, (2.0033, 28.27)),
    (452.639, 6.46, None),
    (24.701, 1.8, (1.6935, 53.2)),  # 15
    (138.787, 2.78, None),
    (0.0, 1.5, None),  # 17: stop
    (-836.911, 2.2, (1.59282, 68.63)),
    (-21.651, 0.7, None),
    (-20.047, 0.84, (1.83481, 42.71)),  # 20
    (-42.325, 1.59, None),
    (37.553, 0.81, (1.883, 40.76)),
    (14.074, 3.1, (1.437, 95.1)),
    (-34.252, 0.84, (1.8061, 40.92)),
    (-56.091, 0.4, None),  # 25
    (66.181, 1.59, (1.497, 81.61)),
    (-47.423, 2.43, None),
    (-11.044, 1.19, (1.62263, 58.16)),
    (-51.66, 0.4, None),
    (146.759, 4.7, (1.59201, 67.02)),  # 30
    (-11.998, 16.58, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.28929e-05, 9.58096e-09, -9.06906e-12, 2.4226e-15),
    4: (-0.649, -1.8266e-05, -7.03189e-08, 1.54826e-10, -3.96107e-13),
    11: (0.0, 6.17651e-06, -2.11234e-08, -1.23434e-10, 0.0),
    12: (0.0, 1.19868e-05, -3.46626e-08, -4.23616e-11, 0.0),
    28: (0.0, 1.07783e-04, 8.79284e-07, 0.0, 0.0),
    29: (0.0, 8.68528e-05, 3.0394e-07, -6.27914e-10, 0.0),
    30: (0.0, 6.98081e-06, 2.02837e-07, -9.66083e-10, 0.0),
    31: (0.0, 8.4086e-05, 1.23009e-07, 1.07969e-09, -3.05235e-12),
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
