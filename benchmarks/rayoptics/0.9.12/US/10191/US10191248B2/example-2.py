"""US10191248B2/example-2: miniature camera lens, 7 elements, 7.24 mm, f/1.78. RayOptics 0.9.12.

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
EPD = 7.24 / 1.78
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.737, None),  # 1: stop
    (3.194, 1.306, (1.5438, 55.57)),
    (-99.0, 0.025, None),
    (4.434, 0.336, (1.6391, 23.25)),
    (2.572, 0.899, None),  # 5
    (61.967, 0.537, (1.5348, 55.66)),
    (-18.462, 0.025, None),
    (99.0, 0.643, (1.5348, 55.66)),
    (84.0, 0.709, None),
    (-12.706, 0.59, (1.5348, 55.66)),  # 10
    (-3.032, 0.025, None),
    (-11.488, 1.497, (1.6142, 25.58)),
    (-44.493, 0.417, None),
    (-99.0, 0.78, (1.5348, 55.66)),
    (3.131, 0.34, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.713, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.211e-03, -6.238e-04, 2.808e-04, -3.399e-05, 0.0, 0.0, 0.0),
    3: (0.0, 4.682e-03, 1.88e-03, -8.34e-04, 6.919e-05, 0.0, 0.0, 0.0),
    4: (0.0, -2.511e-02, 1.163e-02, -3.26e-03, 3.051e-04, 0.0, 0.0, 0.0),
    5: (0.0, -3.283e-02, 1.227e-02, -3.279e-03, 3.588e-04, 0.0, 0.0, 0.0),
    6: (0.0, -3.311e-03, -2.017e-03, 2.197e-04, -6.487e-05, 0.0, 0.0, 0.0),
    7: (0.0, -2.853e-03, -2.357e-03, 1.569e-04, -2.318e-05, 0.0, 0.0, 0.0),
    8: (0.0, -6.946e-03, -9.364e-05, 5.12e-05, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -9.118e-03, -6.852e-04, -4.378e-05, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -6.338e-03, 3.004e-03, -9.952e-04, 6.164e-05, 0.0, 0.0, 0.0),
    11: (-3.1, 1.866e-03, 1.891e-03, -6.108e-04, 4.524e-05, 0.0, 0.0, 0.0),
    12: (0.0, 6.205e-03, -5.199e-04, -9.594e-04, 3.024e-04, -4.213e-05, 2.16e-06, 0.0),
    13: (0.0, 6.366e-03, -4.132e-03, 8.854e-04, -1.129e-04, 8.766e-06, -3.874e-07, 7.45e-09),
    14: (0.0, -2.394e-02, 9.367e-04, 3.871e-04, -5.232e-05, 2.667e-06, -5.647e-08, 3.325e-10),
    15: (-6.544, -1.926e-02, 2.621e-03, -2.44e-04, 1.436e-05, -4.627e-07, 6.113e-09, 0.0),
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
