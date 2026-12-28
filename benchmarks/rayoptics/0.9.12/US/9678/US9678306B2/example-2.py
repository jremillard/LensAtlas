"""US9678306B2/example-2: miniature camera lens, 5 elements, 2.72 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.72 / 2.2
HALF_FIELD = 39.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.144, None),  # 1: stop
    (1.211, 0.384, (1.544, 55.57)),
    (10.995, 0.065, None),
    (9.551, 0.19, (1.635, 23.97)),
    (1.828, 0.153, None),  # 5
    (1.865, 0.265, (1.535, 56.16)),
    (4.067, 0.385, None),
    (-1.91, 0.352, (1.544, 55.57)),
    (-0.7, 0.015, None),
    (0.0, 0.2, (1.535, 56.16)),  # 10
    (0.0, 0.099, None),
    (29.76, 0.234, (1.535, 56.16)),
    (0.809, 0.25, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.3125, -6.889e-02, 8.558e-02, -7.591e-01, 9.274e-01, -1.026e-01, -2.958e+00),
    3: (0.0, -3.482e-01, 1.907e+00, -8.068e+00, 1.794e+01, -2.571e+01, 1.694e+01),
    4: (0.0, -5.452e-01, 3.581e+00, -1.233e+01, 2.486e+01, -3.208e+01, 2.178e+01),
    5: (-22.03, -6.307e-02, 1.661e+00, -4.071e+00, 6.064e+00, -7.226e+00, 5.551e+00),
    6: (0.0, -4.443e-01, 4.862e-01, -5.386e-01, 1.267e+00, -1.021e+00, 0.0),
    7: (0.0, -1.37e-01, -1.155e-01, -2.717e-01, 6.931e-01, 0.0, 0.0),
    8: (0.0, 2.417e-01, -9.087e-02, -1.087e-01, -1.457e-01, 9.019e-02, 0.0),
    9: (-3.648, -1.116e-01, 3.334e-01, -1.978e-01, 8.103e-02, -5.739e-02, 1.533e-02),
    10: (0.0, -1.337e-01, -9.032e-03, 1.694e-02, 0.0, 0.0, 0.0),
    11: (0.0, -2.895e-02, -1.506e-02, 2.224e-03, -1.947e-04, 0.0, 0.0),
    12: (0.0, -1.946e-01, 6.05e-02, 2.015e-02, -1.493e-02, 3.095e-03, -2.22e-04),
    13: (-7.338, -2.089e-01, 1.172e-01, -5.833e-02, 1.557e-02, -2.053e-03, 1.364e-04),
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
