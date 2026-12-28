"""US9229195B2/example-4: miniature camera lens, 5 elements, 2.87 mm, f/2.46. RayOptics 0.9.12.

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
EPD = 2.87 / 2.46
HALF_FIELD = 44.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.02, None),  # 1: stop
    (9.5, 0.767, (1.544, 55.57)),
    (-1.268, 0.055, None),
    (4.464, 0.27, (1.635, 23.91)),
    (1.543, 0.538, None),  # 5
    (-1.417, 0.607, (1.544, 55.57)),
    (-0.953, 0.032, None),
    (2.073, 0.271, (1.535, 56.16)),
    (2.243, 0.169, None),
    (3.638, 0.41, (1.535, 56.16)),  # 10
    (1.291, 0.337, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.635, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.109e-02, -5.878e-01, 1.517e+00, -1.817e+00, 0.0, 0.0, 0.0),
    3: (-10.22, -4.793e-01, 7.284e-01, -1.384e+00, 1.902e+00, -1.174e+00, 0.0, 0.0),
    4: (0.0, -1.186e-01, -7.674e-02, 3.369e-01, -1.941e-01, 0.0, 0.0, 0.0),
    5: (-6.2, -3.728e-02, 6.93e-02, -9.313e-02, 1.192e-01, -6.097e-02, 0.0, 0.0),
    6: (0.1846, 1.606e-01, -1.076e-01, 4.239e-01, -1.92e-01, -2.061e-01, 2.243e-01, -6.194e-02),
    7: (-5.462, -5.923e-01, 9.89e-01, -1.271e+00, 1.186e+00, -5.6e-01, 1.008e-01, 0.0),
    8: (-1.182, -2.542e-01, 1.208e-01, -2.459e-02, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.446e-01, 4.357e-02, -7.494e-03, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -6.492e-02, 3.083e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-3.416, -1.311e-01, 7.851e-02, -4.457e-02, 1.779e-02, -4.425e-03, 5.945e-04, -3.267e-05),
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
