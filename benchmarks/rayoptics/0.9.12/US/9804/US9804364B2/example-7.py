"""US9804364B2/example-7: miniature camera lens, 6 elements, 3.057 mm, f/2.21. RayOptics 0.9.12.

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
EPD = 3.057 / 2.21
HALF_FIELD = 43.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-7.778, 0.419, (1.5438, 55.57)),  # 1
    (-3.966, 0.063, None),
    (0.0, -0.021, None),  # 3: stop
    (4.66, 0.53, (1.5438, 55.57)),
    (-2.607, 0.02, None),  # 5
    (2.678, 0.28, (1.6349, 23.97)),
    (1.305, 0.376, None),
    (3.858, 0.33, (1.6349, 23.97)),
    (2.969, 0.204, None),
    (-3.95, 0.81, (1.5346, 56.16)),  # 10
    (-0.829, 0.04, None),
    (3.17, 0.544, (1.5346, 56.16)),
    (0.8, 0.6, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.442, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -6.049e-02, 4.012e-02, -7.967e-03, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 5.188e-02, -5.692e-02, 8.272e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 7.33e-02, -1.868e-01, 1.472e-01, -8.557e-02, 0.0, 0.0, 0.0),
    5: (5.347, 4.688e-02, -2.166e-01, 2.501e-01, -7.62e-02, 0.0, 0.0, 0.0),
    6: (0.0, -1.27e-01, -1.469e-02, -8.568e-02, 2.791e-01, -1.411e-01, 0.0, 0.0),
    7: (-3.2, -4.689e-02, 1.525e-01, -2.825e-01, 2.719e-01, -9.551e-02, 0.0, 0.0),
    8: (0.0, -1.515e-01, 3.233e-02, 1.235e-01, -1.066e-01, 2.51e-02, 0.0, 0.0),
    9: (0.0, -1.171e-01, 2.544e-02, 1.067e-02, -5.353e-03, -2.398e-04, 0.0, 0.0),
    10: (0.0, 8.962e-02, 7.062e-04, -4.232e-02, 2.859e-02, -5.762e-03, 0.0, 0.0),
    11: (-3.588, -1.249e-01, 1.184e-01, -7.326e-02, 4.326e-02, -9.553e-03, -7.067e-04, 3.237e-04),
    12: (0.0, -1.304e-01, 2.693e-02, -1.936e-03, 1.247e-04, -6.613e-05, 1.617e-05, -1.479e-06),
    13: (-4.866, -7.24e-02, 2.626e-02, -8.132e-03, 1.645e-03, -1.892e-04, 9.21e-06, 0.0),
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
