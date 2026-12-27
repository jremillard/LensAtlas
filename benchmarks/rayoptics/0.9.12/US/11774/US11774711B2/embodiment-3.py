"""US11774711B2/embodiment-3: wide-angle lens, 5 elements, 2.586 mm, f/2.28. RayOptics 0.9.12.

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
EPD = 2.586 / 2.28
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.022, None),  # 1: stop
    (3.51, 0.487, (1.5445, 55.99)),
    (-10.245, 0.321, None),
    (2.49, 0.27, (1.6612, 20.5)),
    (2.842, 0.215, None),  # 5
    (-1.927, 0.695, (1.5445, 55.99)),
    (-0.851, 0.03, None),
    (1.772, 0.3, (1.6612, 20.5)),
    (0.991, 0.358, None),
    (1.405, 0.32, (1.6397, 23.5)),  # 10
    (1.003, 0.518, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.225, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (15.836, -1.9106e-01, 9.7574e-01, -1.3649e+01, 9.0016e+01, -3.2991e+02, 6.2877e+02, -4.8606e+02, 0.0, 0.0),
    3: (3.7737, -2.6147e-01, 4.3394e-01, -3.3849e+00, 1.4077e+01, -3.2419e+01, 3.8867e+01, -1.8182e+01, 0.0, 0.0),
    4: (6.3114, -3.2484e-01, 1.7626e-01, -2.0462e+00, 6.0709e+00, -1.1088e+01, 1.1857e+01, -5.3064e+00, 0.0, 0.0),
    5: (3.4288, -1.8967e-01, 5.9747e-01, -2.8853e+00, 6.6536e+00, -9.0374e+00, 7.511e+00, -3.4947e+00, 6.8128e-01, 0.0),
    6: (-0.64983, -8.2452e-02, 1.1969e+00, -3.5345e+00, 5.9e+00, -5.5366e+00, 2.7854e+00, -5.9231e-01, 0.0, 0.0),
    7: (-0.65259, 2.4302e-01, 1.0479e+00, -7.697e+00, 2.341e+01, -4.1622e+01, 4.59e+01, -3.0846e+01, 1.1609e+01, -1.8768e+00),
    8: (-54.793, 6.6798e-01, -1.8352e+00, 2.2881e+00, -1.7413e+00, 7.728e-01, -1.7409e-01, 1.1445e-02, 1.2664e-03, 0.0),
    9: (-11.158, 5.4415e-01, -1.6181e+00, 2.1514e+00, -1.8205e+00, 1.0021e+00, -3.5053e-01, 7.472e-02, -8.8431e-03, 4.456e-04),
    10: (-4.7965, -2.1794e-01, -9.1875e-02, 1.4242e-01, -5.3355e-02, 6.8653e-03, 7.898e-04, -3.7466e-04, 4.7247e-05, -2.1832e-06),
    11: (-1.1287, -5.2442e-01, 3.0857e-01, -1.059e-01, 2.3609e-02, -4.656e-03, 1.0371e-03, -1.8944e-04, 1.9839e-05, -8.5608e-07),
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
