"""US8941772B2/embodiment-3: miniature camera lens, 4 elements, 1.74 mm, f/2.41. RayOptics 0.9.12.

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
EPD = 1.74 / 2.41
HALF_FIELD = 39.32

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.045, None),  # 1: stop
    (0.86, 0.28, (1.5346, 56.16)),
    (2.211, 0.115, None),
    (1.098, 0.2, (1.5346, 56.16)),
    (1.098, 0.202, None),  # 5
    (-1.502, 0.378, (1.5346, 56.16)),
    (-0.391, 0.02, None),
    (104.897, 0.261, (1.5346, 56.16)),
    (0.452, 0.12, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.415, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.025, 2.177e-01, -8.872e-01, -7.061e+00, -1.026e+01, 0.0, 0.0, 0.0),
    3: (-36.95, -1.379e+00, -2.551e+00, -4.31e+00, 5.293e+01, 0.0, 0.0, 0.0),
    4: (-11.04, -1.121e+00, -9.762e+00, -2.261e+00, 2.446e+02, 0.0, 0.0, 0.0),
    5: (1.544, -4.286e-01, -8.324e+00, 9.874e+00, 1.156e+02, -1.186e+02, 0.0, 0.0),
    6: (-25.62, 9.979e-02, -2.732e+00, 7.564e+01, -8.263e+02, 4.4e+03, -1.162e+04, 1.264e+04),
    7: (-3.943, -1.293e+00, 6.545e+00, -1.379e+01, 2.042e+01, 1.122e+02, -4.084e+02, 3.131e+02),
    8: (0.0, -1.6e+00, 2.889e+00, -1.195e+00, 8.953e-01, -1.774e+00, -2.413e+00, 3.475e+00),
    9: (-7.364, -1.251e+00, 3.134e+00, -6.197e+00, 8.038e+00, -6.68e+00, 3.234e+00, -7.514e-01),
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
