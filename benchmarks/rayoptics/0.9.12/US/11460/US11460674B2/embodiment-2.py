"""US11460674B2/embodiment-2: miniature camera lens, 5 elements, 3.52 mm, f/1.65. RayOptics 0.9.12.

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
EPD = 3.52 / 1.65
HALF_FIELD = 39.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.42, None),  # 1: stop
    (1.377, 0.693, (1.5444, 55.82)),
    (7.811, 0.06, None),
    (-36.371, 0.214, (1.661, 20.53)),
    (6.545, 0.356, None),  # 5
    (-7.987, 0.236, (1.661, 20.53)),
    (-12.949, 0.348, None),
    (-8.818, 0.742, (1.5444, 55.82)),
    (-1.213, 0.361, None),
    (-15.685, 0.304, (1.5236, 55.69)),  # 10
    (1.226, 0.374, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.39, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.41208, -4.1474e-02, 1.7256e-01, -6.4743e-01, 1.3454e+00, -1.7004e+00, 1.1832e+00, -3.5892e-01),
    3: (-16.153, -5.9432e-02, 1.2613e-01, -3.1644e-01, 7.9093e-01, -1.2286e+00, 8.9722e-01, -2.473e-01),
    4: (89.93, -3.1206e-02, 1.8335e-01, -1.8693e-01, 9.6825e-02, -1.6446e-02, -4.3045e-02, 5.973e-02),
    5: (32.206, 3.7595e-02, 1.3124e-01, -5.4551e-01, 2.3458e+00, -5.2763e+00, 5.7496e+00, -2.3361e+00),
    6: (83.112, -1.6608e-01, -1.2559e-01, 3.276e-02, 3.9514e-01, -9.0785e-01, 3.9597e-01, 2.7843e-01),
    7: (-90.002, -1.1907e-01, -2.402e-01, 7.0714e-01, -1.4875e+00, 1.9477e+00, -1.432e+00, 4.7871e-01),
    8: (-90.006, 1.3209e-02, -1.1855e-01, 1.9185e-01, -1.7577e-01, 9.9004e-02, -3.55e-02, 5.8552e-03),
    9: (-0.82337, 1.6761e-01, -1.9139e-01, 1.7512e-01, -5.4664e-02, -5.417e-03, 5.8834e-03, -8.3621e-04),
    10: (43.98, -3.1333e-01, 2.2719e-01, -8.7178e-02, 2.1916e-02, -3.6018e-03, 3.4863e-04, -1.4854e-05),
    11: (-7.4901, -1.7142e-01, 1.2004e-01, -5.7027e-02, 1.7253e-02, -3.2341e-03, 3.3562e-04, -1.4443e-05),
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
