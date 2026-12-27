"""US9804364B2/example-14: miniature camera lens, 6 elements, 3.407 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 3.407 / 2.25
HALF_FIELD = 40.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.087, 0.35, (1.5348, 55.66)),  # 1
    (-2.196, 0.025, None),
    (0.0, 0.06, None),  # 3: stop
    (2.246, 0.738, (1.5348, 55.66)),
    (-5.122, 0.206, None),  # 5
    (-2.265, 0.22, (1.6349, 23.97)),
    (-6.043, 0.288, None),
    (-20.851, 0.483, (1.5438, 55.57)),
    (-4.027, 0.183, None),
    (-1.807, 0.711, (1.6142, 25.58)),  # 10
    (-1.297, 0.047, None),
    (6.19, 0.774, (1.6142, 25.58)),
    (1.176, 0.29, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.428, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -8.829e-02, 5.681e-02, -2.68e-02, 3.073e-02, -1.77e-02, 4.523e-03, 0.0),
    2: (0.0, -1.267e-02, 1.221e-02, 1.892e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 2.939e-02, -1.948e-02, -4.638e-02, 0.0, 0.0, 0.0, 0.0),
    5: (-46.49, -2.237e-01, -4.588e-02, 2.215e-01, -1.445e-01, 1.533e-02, 2.98e-03, 3.712e-04),
    6: (1.256, -2.829e-01, 3.552e-01, 1.125e-01, -1.84e-01, 3.501e-02, 1.028e-02, 4.907e-04),
    7: (0.0, -1.643e-01, 2.857e-01, 1.984e-02, -2.044e-01, 1.561e-01, -3.104e-02, -2.628e-04),
    8: (0.0, -7.447e-02, -1.123e-01, 1.666e-01, -1.725e-01, 4.868e-02, 2.563e-02, 3.575e-04),
    9: (9.188, -6.094e-02, 1.883e-02, -1.224e-02, -3.312e-03, -6.852e-03, 5.909e-03, 7.979e-06),
    10: (1.181, 6.994e-02, -4.09e-02, 2.777e-02, -5.877e-03, -7.23e-03, 5.464e-03, 5.198e-05),
    11: (-0.4577, 1.523e-01, -1.523e-01, 1.097e-01, -5.331e-02, 1.535e-02, -1.272e-03, -1.67e-06),
    12: (1.039, -1.859e-01, 2.083e-02, -1.927e-02, 1.205e-02, -3.271e-03, 5.442e-04, -1.275e-05),
    13: (-5.683, -7.655e-02, 3.04e-02, -1.144e-02, 3.031e-03, -5.277e-04, 5.271e-05, -2.263e-06),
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
