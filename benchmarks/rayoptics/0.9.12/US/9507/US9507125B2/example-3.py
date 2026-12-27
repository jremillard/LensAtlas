"""US9507125B2/example-3: miniature camera lens, 7 elements, 7.51 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.51 / 2.6
HALF_FIELD = 37.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.135, 0.468, (1.5438, 55.57)),  # 1
    (8.081, 0.237, None),
    (0.0, 0.0, None),  # 3: stop
    (9.482, 0.504, (1.5438, 55.57)),
    (-22.482, 0.018, None),  # 5
    (5.24, 0.531, (1.6349, 23.97)),
    (2.805, 0.385, None),
    (13.532, 0.577, (1.5438, 55.57)),
    (-8.307, 0.931, None),
    (-2.499, 1.525, (1.5438, 55.57)),  # 10
    (-2.502, 0.02, None),
    (5.829, 1.256, (1.5438, 55.57)),
    (4.686, 0.852, None),
    (42.9885, 1.003, (1.6142, 25.58)),
    (6.076, 0.3, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 1.175, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.543e-03, -8.319e-04, -2.061e-04, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -5.877e-03, -1.569e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 3.955e-03, -7.688e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 3.611e-03, -2.045e-03, -1.205e-03, 3.101e-04, 0.0, 0.0, 0.0),
    6: (-25.24, -6.488e-03, -9.311e-04, -1.79e-04, 1.416e-04, 0.0, 0.0, 0.0),
    7: (-6.329, -2.996e-03, 3.512e-04, 1.065e-04, -6.606e-05, 2.286e-05, -3.032e-06, 0.0),
    8: (0.0, 1.251e-03, 9.098e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 7.155e-03, 2.436e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.606e-02, -1.064e-04, 2.067e-04, 0.0, 0.0, 0.0, 0.0),
    11: (-0.9535, 2.462e-05, 8.496e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.209e-02, 1.609e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -9.586e-03, 1.332e-06, 8.035e-06, -4.396e-07, 0.0, 0.0, 0.0),
    14: (0.0, -7.462e-03, 2.137e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -1.15e-02, 4.407e-04, -6.069e-06, -1.892e-07, 5.041e-09, 1.425e-10, -4.42e-12),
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
