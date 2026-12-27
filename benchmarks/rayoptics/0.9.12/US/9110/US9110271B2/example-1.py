"""US9110271B2/example-1: miniature camera lens, 7 elements, 6.76 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 6.76 / 2.4
HALF_FIELD = 41.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (5.902, 0.76, (1.5438, 55.57)),
    (-13.378, 0.04, None),
    (4.196, 0.576, (1.6142, 25.58)),
    (2.657, 0.692, None),  # 5
    (28.468, 1.381, (1.5438, 55.57)),
    (-5.0, 0.093, None),
    (-7.763, 0.7, (1.6142, 25.58)),
    (36.656, 0.389, None),
    (-4.775, 1.27, (1.5346, 56.16)),  # 10
    (-1.976, 0.053, None),
    (14.503, 0.79, (1.6142, 25.58)),
    (7.785, 0.402, None),
    (6.1147, 1.0, (1.5346, 56.16)),
    (2.1731, 0.8, None),  # 15
    (0.0, 0.3, (1.564, 51.3)),
    (0.0, 0.834, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 4.733e-04, -1.803e-04, -1.476e-04, 2.594e-05, 0.0, 0.0, 0.0),
    3: (0.0, 7.844e-03, 5.631e-04, -1.398e-03, 2.751e-04, 0.0, 0.0, 0.0),
    4: (0.0, -1.319e-02, 5.781e-03, -2.083e-03, 2.493e-04, 0.0, 0.0, 0.0),
    5: (0.0, -2.924e-02, 7.339e-03, -1.724e-03, 1.331e-04, 0.0, 0.0, 0.0),
    6: (0.0, -2.453e-03, -1.303e-03, 3.33e-04, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.052e-03, -1.235e-03, 7.037e-05, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.594e-02, 1.226e-03, 1.055e-04, -1.756e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.427e-02, 1.694e-03, -1.569e-04, 8.62e-06, 0.0, 0.0, 0.0),
    10: (0.0, 3.293e-03, 1.077e-03, -1.025e-04, 2.582e-06, 0.0, 0.0, 0.0),
    11: (-2.678, -8.922e-03, 1.393e-03, 9.563e-05, -1.118e-05, -6.577e-07, 6.246e-08, 0.0),
    12: (0.0, 7.763e-04, -4.5e-04, 2.34e-05, -2.545e-06, 1.037e-07, 0.0, 0.0),
    13: (0.0, -2.354e-03, -1.456e-04, 3.43e-06, -1.713e-07, 2.734e-08, -7.675e-10, 0.0),
    14: (0.0, -1.419e-02, 5.646e-04, 6.271e-06, -9.263e-07, 1.374e-08, 2.642e-10, -6.317e-12),
    15: (-4.569, -7.74e-03, 4.746e-04, -2e-05, 4.987e-07, -8.5e-09, 9.622e-11, 0.0),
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
