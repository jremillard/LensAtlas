"""US11493738B2/embodiment-1: miniature camera lens, 5 elements, 3.279 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.279 / 2
HALF_FIELD = 39.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.175, None),  # 1: stop
    (1.419, 0.541, (1.5444, 55.82)),
    (25.403, 0.083, None),
    (-18.811, 0.236, (1.661, 20.53)),
    (5.919, 0.224, None),  # 5
    (7.414, 0.319, (1.6153, 25.94)),
    (4.61, 0.204, None),
    (-3.255, 0.713, (1.5444, 55.82)),
    (-1.129, 0.352, None),
    (2.919, 0.453, (1.5346, 55.69)),  # 10
    (0.956, 0.35, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.582, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-17.763, 7.0217e-01, -2.0308e+00, 4.8646e+00, -7.0437e+00, -2.1361e-01, 2.3558e+01, -4.8721e+01, 4.5382e+01, -1.69e+01),
    3: (-13831.0, -2.1603e-02, -4.0746e-01, 1.837e+00, -4.8879e+00, 2.4672e+00, 1.9739e+01, -5.7973e+01, 6.8491e+01, -3.0852e+01),
    4: (205.76, -3.9786e-02, 4.4662e-01, -6.6149e-01, 8.697e-01, -3.9565e+00, 1.5368e+01, -3.2603e+01, 3.7477e+01, -1.7988e+01),
    5: (-96.675, 2.5482e-02, 2.0083e-01, 2.3137e-01, 5.4382e+00, -5.2581e+01, 2.0073e+02, -3.9993e+02, 4.1452e+02, -1.7662e+02),
    6: (16.504, -2.8677e-01, -1.0251e+00, 7.4261e+00, -2.7797e+01, 5.7857e+01, -5.3768e+01, -1.4376e+01, 6.9248e+01, -3.894e+01),
    7: (-250.82, 9.5426e-02, -1.2911e+00, 4.1918e+00, -8.2104e+00, 8.1102e+00, 1.9616e+00, -1.3362e+01, 1.2012e+01, -3.5678e+00),
    8: (1.3999, -2.2606e-02, 1.412e-02, -5.181e-01, 1.3305e+00, -1.7474e+00, 2.5865e+00, -2.807e+00, 1.3117e+00, -1.5423e-01),
    9: (-2.4837, -2.3101e-01, 4.5549e-01, -9.5226e-01, 1.2404e+00, -8.7956e-01, 1.8709e-01, 2.5694e-01, -2.205e-01, 5.1903e-02),
    10: (-104.15, -3.0592e-01, 2.05e-01, -8.6095e-02, 2.375e-02, -2.4879e-03, -5.3957e-04, 1.9026e-04, -2.2397e-05, 1.3076e-06),
    11: (-6.292, -1.454e-01, 8.9576e-02, -4.1054e-02, 1.2404e-02, -2.3319e-03, 2.2114e-04, 9.8162e-07, -1.9889e-06, 1.1091e-07),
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
