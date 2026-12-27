"""US11644644B2/table-9: miniature camera lens, 3 elements, 1.897 mm, f/2.45. RayOptics 0.9.12.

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
EPD = 1.897 / 2.45
HALF_FIELD = 42.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.557, None),  # 1: stop
    (2.167, 0.529, (1.5444, 55.82)),
    (-4.021, 0.534, None),
    (-1.886, 0.606, (1.5444, 55.82)),
    (-0.664, 0.242, None),  # 5
    (1.874, 0.276, (1.64, 23.54)),
    (0.632, 0.328, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.162, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (8.4921, -7.041e-01, 1.8404e+01, -3.3256e+02, 3.2786e+03, -1.9308e+04, 6.9539e+04, -1.5028e+05, 1.791e+05, -9.0599e+04),
    3: (93.341, -6.6947e-01, 2.8361e+01, -6.0166e+02, 8.1069e+03, -7.0804e+04, 4.1004e+05, -1.5068e+06, 2.9898e+06, -1.7594e+06),
    4: (1.8734, -5.8085e-01, 3.579e+00, -6.629e+01, 5.5956e+02, -2.9141e+03, 9.5106e+03, -1.7808e+04, 1.6726e+04, -5.5395e+03),
    5: (-0.96775, 2.9722e-01, -9.9659e+00, 1.0371e+02, -6.5817e+02, 2.6232e+03, -6.5874e+03, 1.0017e+04, -8.343e+03, 2.9107e+03),
    6: (-41.116, -1.1442e+00, 1.4215e+00, -1.0577e+00, 7.5537e-01, -7.598e-01, 7.6406e-01, -4.7855e-01, 1.5422e-01, -1.9717e-02),
    7: (-4.8549, -6.7796e-01, 1.0556e+00, -1.3505e+00, 1.3444e+00, -1.0084e+00, 5.3154e-01, -1.815e-01, 3.5776e-02, -3.0859e-03),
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
