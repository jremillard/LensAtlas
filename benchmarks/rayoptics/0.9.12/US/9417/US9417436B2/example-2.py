"""US9417436B2/example-2: camera lens, 14 elements, 35.42 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 35.42 / 1.45
HALF_FIELD = 31.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (52.56, 3.67, (1.58313, 59.4)),  # 1
    (25.389, 13.24, None),
    (-177.398, 1.93, (1.48749, 70.2)),
    (42.723, 2.83, None),
    (78.61, 6.08, (1.91082, 35.3)),  # 5
    (-126.409, 4.36, None),
    (-45.423, 1.84, (1.53172, 48.8)),
    (97.064, 2.21, None),
    (75.538, 6.05, (1.497, 81.5)),
    (-101.033, 1.2, (1.80518, 25.4)),  # 10
    (588.889, 0.2, None),
    (88.937, 7.1, (1.72916, 54.7)),
    (-58.874, 7.69, None),
    (46.182, 5.32, (1.91082, 35.3)),
    (-4754.766, 0.96, None),  # 15
    (200.189, 4.85, (1.497, 81.5)),
    (-65.143, 1.56, (1.65412, 39.7)),
    (30.864, 5.83, None),
    (0.0, 6.96, None),  # 19: stop
    (-21.936, 1.5, (1.80518, 25.4)),  # 20
    (-132.55, 3.2, (1.72916, 54.7)),
    (-81.634, 0.33, None),
    (83.033, 7.37, (1.59522, 67.7)),
    (-33.741, 0.15, None),
    (-139.898, 4.36, (1.854, 40.4)),  # 25
    (-41.017, 38.998267, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.08011e-06, -5.77575e-09, 9.49534e-12, -1.96264e-14, 5.7798e-18),
    25: (0.0, -7.38078e-06, -2.8213e-09, 6.15573e-12, -3.38342e-14, 3.92626e-17),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
