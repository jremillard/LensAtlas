"""US9575288B2/example-6: miniature camera lens, 5 elements, 2.95 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 2.95 / 2.04
HALF_FIELD = 37.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.198, None),  # 1: stop
    (1.266, 0.521, (1.544, 55.57)),
    (-3.863, 0.017, None),
    (7.385, 0.19, (1.635, 23.97)),
    (1.287, 0.321, None),  # 5
    (6.63, 0.407, (1.535, 56.16)),
    (6.572, 0.217, None),
    (-4.918, 0.473, (1.535, 56.16)),
    (-0.73, 0.13, None),
    (-7.855, 0.383, (1.535, 56.16)),  # 10
    (0.862, 0.264, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.488, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.687, 2.313e-01, -2.649e-01, 5.908e-01, -7.179e-01, 0.0, 0.0, 0.0),
    3: (0.0, 3.459e-01, -3.524e-01, -6.876e-01, 6.755e-01, 0.0, 0.0, 0.0),
    4: (0.0, 3.157e-02, 7.744e-01, -2.919e+00, 2.589e+00, -6.191e-02, 0.0, 0.0),
    5: (-4.153, -8.522e-02, 1.202e+00, -2.339e+00, 1.767e+00, 1.229e-01, 0.0, 0.0),
    6: (0.0, -2.708e-01, 1.461e-01, 1.127e-01, -7.602e-02, 1.184e-01, 0.0, 0.0),
    7: (0.0, -1.942e-01, -6.385e-02, -1.099e-01, -4.048e-02, 2.1e-01, 0.0, 0.0),
    8: (0.0, 1.043e-01, -1.651e-01, 4.116e-02, -3.319e-01, 2.415e-01, 0.0, 0.0),
    9: (-4.565, -2.657e-01, 6.398e-01, -7.263e-01, 4.704e-01, -1.497e-01, 1.482e-02, 8.389e-04),
    10: (0.0, -2.677e-01, 1.515e-01, -5.736e-03, -9.097e-03, -1.485e-03, 1.584e-03, -2.29e-04),
    11: (-8.364, -2.259e-01, 1.642e-01, -9e-02, 2.871e-02, -4.727e-03, 1.952e-04, 3.103e-05),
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
