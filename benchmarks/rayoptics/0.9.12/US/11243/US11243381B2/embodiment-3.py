"""US11243381B2/embodiment-3: miniature camera lens, 6 elements, 3.78 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.78 / 2.4
HALF_FIELD = 39.98

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.206, None),  # 1: stop
    (1.345, 0.36, (1.5439, 55.95)),
    (1.802, 0.065, None),
    (1.713, 0.267, (1.5439, 55.95)),
    (3.099, 0.184, None),  # 5
    (-9.63, 0.414, (1.5439, 55.95)),
    (-1.568, 0.18, None),
    (-1.201, 0.348, (1.6713, 19.24)),
    (-2.728, 0.355, None),
    (-5.459, 0.623, (1.6713, 19.24)),  # 10
    (-1.853, 0.38, None),
    (-5.999, 0.3, (1.615, 25.92)),
    (1.989, 0.091, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.704, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.2371, -8.6398e-02, 1.8301e-02, -3.4657e-01, 2.4497e-01, -1.6681e-01, 2.667e-01, -8.2431e-01, 0.0, 0.0),
    3: (0.0, -1.7068e-01, 4.7152e-02, -3.1681e-01, 3.4025e-02, -8.8772e-03, -3.8213e-04, -1.0794e-03, 0.0, 0.0),
    4: (0.0, -2.1295e-01, -1.4464e-02, -2.5999e-01, 2.5391e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.2264e-01, 1.1951e-01, -8.322e-01, 1.9814e+00, -1.4523e+00, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.0188e-01, 1.2908e-01, -2.2193e-01, -4.5792e-01, 2.3868e+00, -2.8943e+00, 0.0, 0.0, 0.0),
    7: (0.78487, 2.331e-01, -7.7594e-01, 2.8903e+00, -6.2051e+00, 6.5844e+00, -3.1453e+00, 0.0, 0.0, 0.0),
    8: (0.77133, 5.1024e-01, -1.6472e+00, 4.971e+00, -8.9888e+00, 8.3584e+00, -2.995e+00, 0.0, 0.0, 0.0),
    9: (0.0, 2.5723e-01, -9.0772e-01, 1.3662e+00, -7.9868e-01, -5.6116e-01, 9.9354e-01, -3.513e-01, 0.0, 0.0),
    10: (0.0, 1.1704e-01, -1.8901e-01, -1.4492e+00, 5.834e+00, -1.1366e+01, 1.2889e+01, -8.6048e+00, 3.1097e+00, -4.637e-01),
    11: (0.37403, 1.7435e-01, -1.6959e-01, -3.4047e-01, 1.0347e+00, -1.2653e+00, 8.704e-01, -3.4498e-01, 7.335e-02, -6.455e-03),
    12: (0.0, -2.2135e-01, -1.1739e-01, 2.1615e-01, -1.1779e-01, 3.4913e-02, -5.8691e-03, 5.149e-04, -1.9898e-05, 2.7042e-07),
    13: (-0.8812, -3.678e-01, 2.3338e-01, -1.1325e-01, 3.9795e-02, -9.729e-03, 1.5516e-03, -1.5165e-04, 8.4616e-06, -2.1869e-07),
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
