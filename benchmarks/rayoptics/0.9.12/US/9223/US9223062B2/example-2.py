"""US9223062B2/example-2: miniature camera lens, 4 elements, 2.89 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 2.89 / 2.25
HALF_FIELD = 38.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.343, 0.5, (1.5438, 55.57)),
    (-5.487, 0.03, None),
    (-16.761, 0.3, (1.6142, 25.58)),
    (2.528, 0.555, None),  # 5
    (-3.76, 0.609, (1.5346, 56.16)),
    (-0.821, 0.052, None),
    (4.558, 0.422, (1.5346, 56.16)),
    (0.739, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.626, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1887, -4.009e-02, 3.393e-02, -7.032e-01, 1.333e+00, -1.114e+00, 0.0, 0.0),
    3: (0.0, 2.856e-01, -2.074e+00, 6.083e+00, -8.079e+00, 4.072e+00, 0.0, 0.0),
    4: (0.0, 3.807e-01, -2.068e+00, 5.98e+00, -6.837e+00, 2.927e+00, 0.0, 0.0),
    5: (-1.658, 2.424e-01, -5.114e-01, 9.155e-01, 4.578e-02, -4.114e-01, 0.0, 0.0),
    6: (7.078, 1.307e-01, -1.682e-01, 3.462e-01, -1.256e+00, 1.885e+00, -1.225e+00, 1.71e-01),
    7: (-4.724, -7.304e-02, 5.321e-02, 1.126e-02, -1.971e-02, -5.94e-02, 6.911e-02, -1.987e-02),
    8: (0.0, -3.067e-01, 1.163e-01, 7.651e-03, -6.27e-03, -2.89e-03, 1.432e-03, -1.573e-04),
    9: (-5.573, -1.933e-01, 1.19e-01, -5.932e-02, 1.89e-02, -3.379e-03, 2.234e-04, 7.61e-06),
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
