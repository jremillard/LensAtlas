"""US9671587B2/example-4: miniature camera lens, 4 elements, 4.11 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.11 / 2
HALF_FIELD = 35.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.321, None),  # 1: stop
    (1.763, 0.747, (1.544, 55.57)),
    (-12.64, 0.03, None),
    (11.398, 0.19, (1.635, 23.91)),
    (2.322, 0.501, None),  # 5
    (0.0, 0.58, (1.535, 56.16)),
    (0.0, 0.387, None),
    (40.964, 0.469, (1.544, 55.57)),
    (-1.715, 0.571, None),
    (-3.98, 0.429, (1.535, 56.16)),  # 10
    (2.103, 0.23, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.6, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.2124, 2.005e-03, -6.992e-03, -9.355e-03, -3.074e-03, 1.951e-02, -1.568e-02),
    3: (0.0, -7.788e-02, 3.301e-01, -6.853e-01, 8.469e-01, -6.098e-01, 1.774e-01),
    4: (0.0, -2.16e-01, 6.162e-01, -9.979e-01, 1.122e+00, -7.857e-01, 2.355e-01),
    5: (-4.827, -1.088e-01, 3.191e-01, -3.254e-01, 2.625e-01, -1.589e-01, 5.025e-02),
    6: (0.0, -1.526e-01, 3.244e-02, -7.239e-02, 4.605e-02, -2.733e-02, 0.0),
    7: (0.0, -1.391e-01, -1.487e-02, -2.529e-03, -1.321e-03, 0.0, 0.0),
    8: (0.0, 6.474e-03, -4.307e-03, -1.908e-02, 7.613e-03, -1.022e-03, 0.0),
    9: (-5.45, -7.912e-03, 4.796e-02, -2.867e-02, 6.169e-03, -3.491e-04, 0.0),
    10: (0.0, -8.903e-02, 1.602e-02, 3.065e-03, -5.86e-04, 2.797e-06, 0.0),
    11: (-8.828, -7.811e-02, 2.612e-02, -6.599e-03, 9.215e-04, -6.064e-05, 1.052e-06),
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
