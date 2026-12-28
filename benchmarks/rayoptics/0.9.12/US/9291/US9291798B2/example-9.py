"""US9291798B2/example-9: miniature camera lens, 6 elements, 6.909 mm, f/2.41. RayOptics 0.9.12.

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
EPD = 6.909 / 2.41
HALF_FIELD = 41.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.23, None),  # 1: stop
    (3.4, 1.281, (1.5438, 55.57)),
    (-10.751, 0.114, None),
    (32.75, 0.45, (1.6349, 23.97)),
    (4.09, 0.501, None),  # 5
    (10.92, 0.716, (1.5346, 56.16)),
    (-105.924, 0.501, None),
    (-3.044, 1.083, (1.5346, 56.16)),
    (-2.194, 0.053, None),
    (7.154, 0.769, (1.6142, 25.58)),  # 10
    (7.331, 0.731, None),
    (-21.18, 1.0, (1.5346, 56.16)),
    (3.815, 0.7, None),
    (0.0, 0.3, (1.564, 51.3)),
    (0.0, 0.603, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.054e-03, -1.032e-03, 1.635e-04, -1.975e-04, 0.0, 0.0, 0.0),
    3: (0.0, 7.097e-03, -6.396e-03, -5.385e-04, 2.329e-04, 0.0, 0.0, 0.0),
    4: (0.0, 1.854e-03, -3.369e-04, -2.67e-03, 6.838e-04, 0.0, 0.0, 0.0),
    5: (0.0, -9.973e-03, 6.64e-03, -2.29e-03, 3.7e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.741e-02, 1.031e-03, -3.293e-04, 1.826e-04, 0.0, 0.0, 0.0),
    7: (0.0, -7.205e-03, -2.31e-04, -1.787e-04, 1.002e-04, 0.0, 0.0, 0.0),
    8: (0.0, 1.689e-02, 1.595e-03, 2.109e-05, -2.603e-05, 0.0, 0.0, 0.0),
    9: (-2.488, -8.823e-03, 2.685e-03, 9.872e-05, -2.21e-05, -1.308e-06, 8.363e-08, 0.0),
    10: (0.0, -1.043e-02, 3.311e-04, -4.17e-05, -5.012e-06, 4.209e-07, 0.0, 0.0),
    11: (0.0, -6.524e-03, -2.498e-04, 1.449e-05, -5.031e-07, -5.571e-10, 1.274e-09, 0.0),
    12: (0.0, -9.314e-03, 5.346e-04, 6.335e-06, -9.193e-07, 1.189e-08, 1.7e-10, -1.078e-12),
    13: (-10.0, -8.578e-03, 5.101e-04, -2.015e-05, 4.062e-07, -7.831e-09, 1.639e-10, 0.0),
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
