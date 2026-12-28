"""US10598896B2/embodiment-1: miniature camera lens, 6 elements, 3.803 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.803 / 2.1
HALF_FIELD = 38.205

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (1.898, 0.24, (1.6355, 23.97)),
    (1.429, 0.05, None),
    (1.635, 0.628, (1.5445, 55.99)),
    (-13.637, 0.594, None),  # 5
    (-5.481, 0.54, (1.8211, 24.06)),
    (36.355, 0.157, None),
    (-2.486, 0.489, (1.713, 53.94)),
    (-1.664, 0.035, None),
    (3.492, 0.553, (1.5352, 56.09)),  # 10
    (-18.555, 0.724, None),
    (-2.062, 0.24, (1.5352, 56.09)),
    (5.535, 0.185, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.0425, 5.5549e-03, -3.0037e-02, -3.286e-02, 2.5692e-02, 2.7656e-02, -6.7422e-02, 3.4143e-02),
    3: (-3.7751, 1.7671e-02, -2.5368e-02, -7.6594e-02, 8.7452e-02, -4.8659e-02, -3.8439e-03, 1.2293e-02),
    4: (-3.6136, 5.7074e-02, 1.5471e-02, -3.7096e-02, 3.0193e-02, -1.2679e-04, 2.8017e-03, -6.0202e-03),
    5: (0.0, -3.9324e-02, 1.2339e-02, 1.8242e-02, -3.0515e-02, 5.1406e-02, -1.6213e-02, -9.5158e-03),
    6: (0.0, -1.5836e-01, 4.3049e-03, 4.4188e-02, -7.1146e-02, 1.4227e-02, 6.7006e-02, -4.6207e-02),
    7: (0.0, -1.2548e-01, 4.788e-02, -1.1671e-02, 3.6146e-03, 2.4919e-03, -1.4707e-03, 1.1451e-04),
    8: (1.6614, 5.3357e-02, -1.0186e-02, 1.8785e-02, 1.3051e-03, -2.1107e-03, -4.3985e-04, 3.4384e-04),
    9: (-2.7142, -4.2475e-02, 1.1179e-02, 6.5232e-03, -8.8348e-04, -1.8274e-05, 2.4807e-04, -7.9514e-05),
    10: (0.0, -4.1333e-02, 1.4675e-03, 6.0333e-04, -1.2409e-04, -3.7999e-05, -2.0028e-06, -1.2541e-06),
    11: (0.0, 9.2393e-03, -2.3296e-04, 2.894e-04, -8.3053e-05, -3.1349e-05, -6.8904e-07, 1.0702e-06),
    12: (-4.0281, -2.3272e-02, 5.4955e-03, 3.9077e-04, -1.19e-04, -1.3768e-05, -5.3029e-07, 7.5351e-07),
    13: (2.0042, -2.776e-02, 1.5502e-03, 1.0525e-04, -2.2409e-05, -5.6358e-06, -1.5137e-07, 1.1059e-07),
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
