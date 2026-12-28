"""US11209619B2/embodiment-2: miniature camera lens, 3 elements, 2.271 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.271 / 2.2
HALF_FIELD = 38.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.06, None),  # 1: stop
    (1.194, 0.454, (1.5446, 56.04)),
    (45.638, 0.301, None),
    (-0.862, 0.179, (1.6614, 20.41)),
    (-1.231, 0.401, None),  # 5
    (1.041, 0.58, (1.5352, 56.12)),
    (1.272, 0.606, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-32.659, 2.0112e+00, -1.6453e+01, 1.1427e+02, -5.9054e+02, 1.9429e+03, -3.6362e+03, 2.9379e+03),
    3: (-997.58, -1.0517e+00, 1.1436e+01, -1.5109e+02, 1.1634e+03, -5.2836e+03, 1.2943e+04, -1.3001e+04),
    4: (0.40639, -1.9336e+00, 2.104e+01, -2.1873e+02, 1.7359e+03, -7.5581e+03, 1.7233e+04, -1.6263e+04),
    5: (-0.37765, -1.1947e+00, 2.017e+00, 2.7373e+01, -1.6681e+02, 5.5161e+02, -8.869e+02, 4.9788e+02),
    6: (-6.8258, -1.7452e-01, -1.4712e-01, 4.3071e-01, -3.4375e-01, 1.0324e-01, -1.0289e-03, -3.2882e-03),
    7: (-0.86872, -3.5402e-01, 5.7117e-02, 1.8954e-01, -2.6466e-01, 1.6292e-01, -4.9783e-02, 5.9886e-03),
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
