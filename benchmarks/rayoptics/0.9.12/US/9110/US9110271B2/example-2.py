"""US9110271B2/example-2: miniature camera lens, 7 elements, 6.76 mm, f/2.4. RayOptics 0.9.12.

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
    (0.0, -0.185, None),  # 1: stop
    (4.594, 0.823, (1.5438, 55.57)),
    (-16.373, 0.04, None),
    (5.408, 0.5, (1.6142, 25.58)),
    (3.185, 0.681, None),  # 5
    (-96.794, 1.07, (1.5346, 56.16)),
    (-5.0, 0.05, None),
    (-13.759, 0.7, (1.6142, 25.58)),
    (25.844, 0.402, None),
    (-3.482, 1.17, (1.5346, 56.16)),  # 10
    (-1.955, 0.053, None),
    (9.153, 0.79, (1.6142, 25.58)),
    (5.035, 0.558, None),
    (5.922, 1.055, (1.5346, 56.16)),
    (2.448, 0.7, None),  # 15
    (0.0, 0.3, (1.564, 51.3)),
    (0.0, 0.786, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.727e-04, -9.186e-04, 1.113e-04, -1.114e-04, 0.0, 0.0, 0.0),
    3: (0.0, 5.079e-03, -9.582e-04, -1.166e-03, 1.777e-04, 0.0, 0.0, 0.0),
    4: (0.0, -1.136e-02, 4.624e-03, -2.286e-03, 3.469e-04, 0.0, 0.0, 0.0),
    5: (0.0, -2.352e-02, 5.871e-03, -1.751e-03, 1.681e-04, 0.0, 0.0, 0.0),
    6: (0.0, -5.571e-03, -1.228e-03, -1.266e-04, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.838e-03, -2.322e-03, -1.902e-05, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.684e-02, 1.436e-04, -3.751e-04, 5.333e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.445e-02, 9.193e-04, -1.649e-04, 2.366e-05, 0.0, 0.0, 0.0),
    10: (0.0, 2.918e-03, 2.119e-03, -2.564e-05, -7.078e-06, 0.0, 0.0, 0.0),
    11: (-2.608, -1.281e-02, 2.149e-03, 1.211e-04, -1.42e-05, -9.25e-07, 6.974e-08, 0.0),
    12: (0.0, -5.078e-04, -5.507e-04, 1.93e-05, -2.678e-06, 1.477e-07, 0.0, 0.0),
    13: (0.0, -5.777e-03, -1.324e-04, 4.101e-06, -1.94e-07, 2.571e-08, -7.787e-10, 0.0),
    14: (0.0, -1.507e-02, 5.716e-04, 7.109e-06, -9.253e-07, 1.295e-08, 2.428e-10, -5.5e-12),
    15: (-5.026, -8.309e-03, 4.648e-04, -1.959e-05, 5.065e-07, -7.576e-09, 6.471e-11, 0.0),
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
