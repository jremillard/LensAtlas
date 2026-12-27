"""US9798116B2/example-6: miniature camera lens, 5 elements, 4.71 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.71 / 2.2
HALF_FIELD = 35.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.39, None),  # 1: stop
    (1.614, 0.628, (1.544, 55.57)),
    (12.591, 0.088, None),
    (4.535, 0.22, (1.635, 23.97)),
    (2.161, 0.599, None),  # 5
    (-6.796, 0.307, (1.544, 55.57)),
    (-2.857, 0.369, None),
    (-1.113, 0.277, (1.639, 23.23)),
    (-1.335, 0.389, None),
    (3.017, 0.948, (1.544, 55.57)),  # 10
    (1.951, 0.204, None),
    (0.0, 0.322, (1.535, 55.66)),
    (0.0, 0.115, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.729, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 9.239e-04, 1.929e-02, -2.631e-02, -2.527e-03, 3.072e-02, -1.692e-02, 0.0),
    3: (24.74, -5.801e-02, 5.65e-02, -1.45e-02, -8.675e-03, 1.08e-02, -8.963e-03, 0.0),
    4: (-50.29, -7.901e-02, 9.725e-02, 1.355e-02, -5.394e-02, 1.46e-02, 0.0, 0.0),
    5: (-8.615, 2.753e-02, 5.177e-02, 7.271e-02, -1.021e-01, 5.637e-02, -2.927e-03, 0.0),
    6: (0.0, -9.798e-02, -2.279e-02, 1.802e-02, 2.425e-02, -6.249e-03, 1.228e-02, -8.61e-03),
    7: (2.349, -2.487e-02, -4.689e-02, 5.196e-02, 0.0, 0.0, 0.0, 0.0),
    8: (-4.092, -2.818e-02, -2.885e-03, 4.449e-02, -1.898e-02, -1.577e-03, 1.383e-03, 0.0),
    9: (-0.7796, 8.952e-02, -2.53e-02, 1.211e-02, 3.216e-03, -1.315e-03, -6.889e-04, 1.876e-04),
    10: (-26.27, -1.046e-01, 3.896e-02, -1.86e-02, 7.501e-03, -1.659e-03, 1.834e-04, -8.133e-06),
    11: (-9.941, -5.639e-02, 1.065e-02, -3.088e-03, 7.829e-04, -1.128e-04, 8.11e-06, -2.241e-07),
    12: (0.0, -7.612e-03, -1.015e-04, 4.157e-05, 1.265e-07, 0.0, 0.0, 0.0),
    13: (0.0, 6.29e-03, -1.65e-03, -2.549e-06, 5.363e-06, 0.0, 0.0, 0.0),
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
# From surface 11, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
