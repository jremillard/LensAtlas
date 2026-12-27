"""US11644644B2/table-1: miniature camera lens, 3 elements, 1.939 mm, f/2.45. RayOptics 0.9.12.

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
EPD = 1.939 / 2.45
HALF_FIELD = 41.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.424, None),  # 1: stop
    (2.308, 0.405, (1.5444, 55.82)),
    (-4.566, 0.62, None),
    (-1.048, 0.503, (1.5444, 55.82)),
    (-0.536, 0.1, None),  # 5
    (0.899, 0.239, (1.64, 23.54)),
    (0.465, 0.624, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.182, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.2587, -7.8215e-01, 1.9663e+01, -3.3843e+02, 3.2862e+03, -1.928e+04, 6.9534e+04, -1.505e+05, 1.7901e+05, -8.9776e+04),
    3: (70.634, -8.5688e-01, 2.6916e+01, -5.8488e+02, 8.0273e+03, -7.1243e+04, 4.1081e+05, -1.4869e+06, 3.0578e+06, -2.709e+06),
    4: (-2.4859, -4.0915e-01, 1.9288e+00, -6.2157e+01, 5.6035e+02, -2.9282e+03, 9.4371e+03, -1.7644e+04, 1.7571e+04, -7.4441e+03),
    5: (-2.2686, 8.996e-02, -1.0761e+01, 1.0489e+02, -6.5753e+02, 2.6224e+03, -6.5884e+03, 1.0022e+04, -8.3281e+03, 2.8777e+03),
    6: (-2.3923, -1.068e+00, 1.3857e+00, -1.0792e+00, 7.4759e-01, -7.6779e-01, 7.7212e-01, -4.7724e-01, 1.5399e-01, -2.0039e-02),
    7: (-3.2972, -6.6758e-01, 1.0667e+00, -1.3526e+00, 1.344e+00, -1.0078e+00, 5.3199e-01, -1.8148e-01, 3.5288e-02, -2.9379e-03),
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
