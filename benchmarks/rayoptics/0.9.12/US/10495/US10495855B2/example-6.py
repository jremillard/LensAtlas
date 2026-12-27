"""US10495855B2/example-6: miniature camera lens, 7 elements, 6.784 mm, f/2.41. RayOptics 0.9.12.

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
EPD = 6.784 / 2.41
HALF_FIELD = 41.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.551, 0.656, (1.5438, 55.57)),  # 1
    (-19.094, -0.009, None),
    (0.0, 0.05, None),  # 3: stop
    (3.42, 0.465, (1.6142, 25.58)),
    (2.777, 0.592, None),  # 5
    (-61.014, 1.211, (1.5346, 56.16)),
    (-3.5, 0.052, None),
    (-7.043, 0.867, (1.6142, 25.58)),
    (20.788, 0.503, None),
    (-3.693, 1.224, (1.5346, 56.16)),  # 10
    (-1.929, 0.053, None),
    (16.832, 0.829, (1.6112, 25.58)),
    (7.928, 0.537, None),
    (6.4006, 1.0, (1.5346, 56.16)),
    (2.3387, 0.8, None),  # 15
    (0.0, 0.3, (1.564, 51.3)),
    (0.0, 0.773, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.835e-03, -1.993e-03, 7.5e-04, -1.947e-04, 0.0, 0.0, 0.0),
    2: (0.0, 4.028e-03, -3.504e-04, -4.328e-04, -2.621e-05, 0.0, 0.0, 0.0),
    4: (0.0, -1.959e-02, 4.377e-03, -1.64e-03, 7.274e-05, 0.0, 0.0, 0.0),
    5: (0.0, -2.873e-02, 4.153e-03, -1.392e-03, 4.673e-05, 0.0, 0.0, 0.0),
    6: (0.0, -1.476e-03, -1.217e-03, -1.763e-04, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -4.28e-04, -2.006e-03, -2.511e-04, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -2.07e-02, 5.45e-05, -4.224e-04, 5.841e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.648e-02, 1.379e-03, -1.328e-04, 1.979e-05, 0.0, 0.0, 0.0),
    10: (0.0, 1.209e-03, 1.954e-03, -3.294e-05, -4.819e-06, 0.0, 0.0, 0.0),
    11: (-2.602, -1.182e-02, 1.76e-03, 1.226e-04, -1.221e-05, -8.281e-07, 5.965e-08, 0.0),
    12: (0.0, 2.749e-03, -7.283e-04, 3.11e-05, -1.901e-06, 6.359e-08, 0.0, 0.0),
    13: (0.0, -3.373e-03, -1.473e-04, 5.12e-06, -2.92e-07, 2.409e-08, -5.741e-10, 0.0),
    14: (0.0, -1.657e-02, 6.112e-04, 8.132e-06, -9.332e-07, 1.231e-08, 2.203e-10, -4.533e-12),
    15: (-4.83, -8.723e-03, 5.285e-04, -2.169e-05, 5.06e-07, -6.843e-09, 5.44e-11, 0.0),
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
