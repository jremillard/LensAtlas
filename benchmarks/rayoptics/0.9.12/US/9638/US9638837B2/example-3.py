"""US9638837B2/example-3: miniature camera lens, 5 elements, 2.93 mm, f/2.44. RayOptics 0.9.12.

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
EPD = 2.93 / 2.44
HALF_FIELD = 37.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.13, None),  # 1: stop
    (1.112, 0.363, (1.544, 55.57)),
    (-8.037, 0.024, None),
    (8.252, 0.23, (1.635, 23.97)),
    (1.421, 0.215, None),  # 5
    (13.123, 0.289, (1.544, 55.57)),
    (-7.101, 0.26, None),
    (-1.79, 0.269, (1.544, 55.57)),
    (-1.948, 0.281, None),
    (1.467, 0.54, (1.535, 56.16)),  # 10
    (1.018, 0.19, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.528, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.82, 1.546e-01, -1.174e-01, 5.35e-01, -1.832e+00, 6.917e-01, 0.0, 0.0),
    3: (0.0, 3.502e-01, -8.411e-01, -1.449e-01, 1.278e+00, -1.288e+00, 0.0, 0.0),
    4: (-82.87, 2.954e-01, -3.481e-01, -9.16e-01, 1.563e+00, 1.43e+00, -1.485e+00, 0.0),
    5: (0.0, 4.459e-03, 5.797e-01, -9.623e-01, 1.035e+00, 5.311e-01, -8.18e-01, 0.0),
    6: (81.59, -2.059e-01, 3.044e-01, 2.54e-01, 8.77e-01, -1.413e+00, 1.076e+00, 0.0),
    7: (60.88, -2.05e-01, 8.499e-02, 1.632e-01, -4.477e-01, 7.227e-01, 1.384e+00, 0.0),
    8: (-0.4286, 1.616e-01, -7.691e-01, 6.166e-01, -4.091e-01, -2.883e-01, 3.314e-02, -9.256e-01),
    9: (1.163, 3.392e-02, 1.096e-01, -1.851e-01, 3.648e-02, 2.362e-02, 1.186e-02, -2.775e-02),
    10: (-13.56, -2.619e-01, 1.13e-01, -7.046e-03, -5.748e-03, -2.364e-03, 2.25e-04, 3.075e-04),
    11: (-5.698, -1.646e-01, 8.086e-02, -3.211e-02, 5.963e-03, -1.548e-05, -1.355e-04, -4.675e-07),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
