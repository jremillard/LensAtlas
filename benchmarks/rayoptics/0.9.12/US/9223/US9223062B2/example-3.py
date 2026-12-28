"""US9223062B2/example-3: miniature camera lens, 4 elements, 2.88 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 2.88 / 2.04
HALF_FIELD = 38.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.468, 0.672, (1.5438, 55.57)),
    (-4.375, 0.03, None),
    (-5.883, 0.3, (1.6142, 25.58)),
    (3.685, 0.464, None),  # 5
    (-3.178, 0.815, (1.5346, 56.16)),
    (-0.677, 0.03, None),
    (3.537, 0.407, (1.5346, 56.16)),
    (0.584, 0.4, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.476, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.8696, -5.026e-02, -2.862e-02, -1.403e-01, 1.778e-01, -3.444e-01, 0.0, 0.0),
    3: (0.0, 3.342e-01, -2.587e+00, 5.997e+00, -6.734e+00, 2.844e+00, 0.0, 0.0),
    4: (0.0, 3.947e-01, -2.618e+00, 6.024e+00, -6.538e+00, 2.852e+00, 0.0, 0.0),
    5: (-0.3749, 2.103e-01, -4.832e-01, 8.413e-01, -5.807e-01, 1.911e-01, 0.0, 0.0),
    6: (2.899, 1.164e-01, -3.02e-01, 4.881e-01, -1.036e+00, 1.657e+00, -1.431e+00, 5.161e-01),
    7: (-4.281, -1.777e-01, 6.175e-02, -1.403e-03, 3.722e-03, -5.267e-02, 7.486e-02, -2.464e-02),
    8: (0.0, -3.266e-01, 1.185e-01, 5.445e-03, -5.885e-03, -2.689e-03, 1.46e-03, -1.777e-04),
    9: (-4.864, -1.709e-01, 1.09e-01, -5.331e-02, 1.689e-02, -3.202e-03, 3.031e-04, -8.942e-06),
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
