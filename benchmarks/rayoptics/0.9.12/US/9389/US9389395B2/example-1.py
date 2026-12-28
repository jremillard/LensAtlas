"""US9389395B2/example-1: miniature camera lens, 4 elements, 2.82 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 2.82 / 2.3
HALF_FIELD = 38.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (1.18, 0.541, (1.5438, 55.57)),
    (-5.661, 0.053, None),
    (-2.977, 0.19, (1.6349, 23.97)),
    (9.657, 0.454, None),  # 5
    (-2.123, 0.739, (1.5348, 55.66)),
    (-0.613, 0.044, None),
    (16.194, 0.374, (1.5348, 55.66)),
    (0.639, 0.23, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.638, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.17e-02, 4.515e-01, -2.817e+00, 6.805e+00, -7.731e+00, 0.0, 0.0),
    3: (0.0, 2.253e-01, -1.478e+00, 4.213e-01, 3.311e+00, -4.425e+00, 0.0, 0.0),
    4: (0.0, 7.881e-01, -2.821e+00, 3.625e+00, -3.835e-01, -1.333e+00, 0.0, 0.0),
    5: (-9.778, 6.377e-01, -2.697e-01, -7.612e+00, 4.56e+01, -1.22e+02, 1.665e+02, -9.143e+01),
    6: (0.0, 2.909e-02, 1.882e-01, -2.127e+00, 4.681e+00, -4.499e+00, 1.308e+00, 0.0),
    7: (-4.069, -2.226e-01, 1.632e-01, -2.824e-01, 2.705e-01, -1.388e-01, 1.613e-01, -8.158e-02),
    8: (0.0, -1.923e-01, -1.623e-01, 2.968e-01, -1.377e-01, 2.047e-02, 1.973e-03, -6.207e-04),
    9: (-6.25, -2.05e-01, 1.49e-01, -9.805e-02, 4.63e-02, -1.426e-02, 2.475e-03, -1.787e-04),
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
