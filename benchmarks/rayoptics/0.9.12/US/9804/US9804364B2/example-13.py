"""US9804364B2/example-13: miniature camera lens, 6 elements, 3.408 mm, f/2.26. RayOptics 0.9.12.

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
EPD = 3.408 / 2.26
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.886, 0.35, (1.5348, 55.66)),  # 1
    (-2.233, 0.025, None),
    (0.0, 0.06, None),  # 3: stop
    (2.096, 0.747, (1.5348, 55.66)),
    (-4.044, 0.173, None),  # 5
    (-2.032, 0.22, (1.6349, 23.97)),
    (-7.701, 0.268, None),
    (-25.63, 0.574, (1.5438, 55.57)),
    (-4.045, 0.246, None),
    (-1.885, 0.591, (1.6142, 25.58)),  # 10
    (-1.421, 0.047, None),
    (4.133, 0.759, (1.5348, 55.66)),
    (1.088, 0.32, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.413, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -7.311e-02, 5.388e-02, -4.853e-02, 3.39e-02, 3.805e-04, -4.346e-03, 0.0),
    2: (0.0, -1.49e-02, -2.334e-03, 2.356e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.401e-02, -2.387e-02, -7.272e-02, 0.0, 0.0, 0.0, 0.0),
    5: (-15.95, -2.358e-01, -5.719e-02, 2.254e-01, -1.333e-01, 2.467e-02, -1.423e-02, 0.0),
    6: (0.7858, -2.803e-01, 3.673e-01, 1.186e-01, -1.808e-01, 3.472e-02, 6.108e-03, 0.0),
    7: (0.0, -1.51e-01, 2.863e-01, 1.806e-02, -2.054e-01, 1.547e-01, -3.45e-02, 0.0),
    8: (0.0, -9.634e-02, -1.04e-01, 1.942e-01, -1.583e-01, 4.658e-02, 1.299e-02, 0.0),
    9: (8.928, -1.032e-01, 3.758e-02, 2.211e-04, 3.015e-03, -5.074e-03, 4.069e-03, 0.0),
    10: (1.189, 6.2e-02, -2.942e-02, 3.234e-02, -7.435e-03, -9.914e-03, 6.517e-03, 0.0),
    11: (-0.4716, 1.931e-01, -1.579e-01, 1.07e-01, -5.399e-02, 1.521e-02, -1.382e-03, 0.0),
    12: (4.1, -1.732e-01, 2.814e-02, -2.561e-02, 1.107e-02, -3.305e-03, 5.822e-04, 4.3e-05),
    13: (-5.295, -6.714e-02, 2.874e-02, -1.137e-02, 3.021e-03, -5.263e-04, 5.301e-05, -2.313e-06),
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
