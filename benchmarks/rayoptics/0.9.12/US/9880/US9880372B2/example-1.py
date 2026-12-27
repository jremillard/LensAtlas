"""US9880372B2/example-1: miniature camera lens, 5 elements, 3.1 mm, f/2.44. RayOptics 0.9.12.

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
EPD = 3.1 / 2.44
HALF_FIELD = 43.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.038, None),  # 1: stop
    (2.307, 0.57, (1.544, 55.57)),
    (-4.389, 0.294, None),
    (-1.941, 0.24, (1.635, 23.91)),
    (-9.257, 0.03, None),  # 5
    (22.028, 0.392, (1.544, 55.57)),
    (-10.164, 0.178, None),
    (-2.074, 0.477, (1.544, 55.57)),
    (-0.88, 0.03, None),
    (3.9, 0.808, (1.544, 55.57)),  # 10
    (0.992, 0.32, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.824, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.499e-02, -1.121e-01, -2.832e-03, -2.021e-01, -2.03e-01, 0.0, 0.0),
    3: (0.0, -2.26e-01, -9.348e-02, 1.82e-02, -1.01e-01, 2.676e-01, -3.692e-01, 0.0),
    4: (0.0, -2.763e-01, 1.893e-01, 9.114e-02, 6.334e-02, -8.906e-02, -1.363e-02, 0.0),
    5: (0.0, -1.582e-01, 2.256e-01, 3.35e-02, -1.695e-01, 1.07e-01, -4.214e-02, 0.0),
    6: (0.0, -1.026e-01, -3.257e-02, 1.811e-01, -9.791e-02, 2.978e-02, -1.99e-02, 0.0),
    7: (0.0, -8.7e-02, -1.003e-02, -1.091e-02, 3.125e-03, 4.941e-03, 8.576e-03, 0.0),
    8: (0.0, 4.407e-02, 3.671e-03, -9.978e-03, -2.229e-03, 2.221e-03, 4.747e-03, 0.0),
    9: (-0.8362, 1.88e-01, -1.021e-01, 9.964e-02, -2.872e-02, 1.054e-02, 2.131e-03, -2.666e-03),
    10: (0.0, -1.546e-01, 3.839e-02, -1.634e-02, 8.434e-03, -1.888e-03, 2.271e-04, -2.389e-05),
    11: (-5.275, -7.491e-02, 2.715e-02, -8.843e-03, 2.001e-03, -3.041e-04, 2.822e-05, -1.308e-06),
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
