"""US10871636B2/embodiment-3: miniature camera lens, 6 elements, 3.312 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.312 / 2.2
HALF_FIELD = 41.51

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (2.023, 0.215, (1.671, 19.24)),
    (1.423, 0.101, None),
    (2.266, 0.24, (1.903, 31.01)),
    (4.206, 0.033, None),  # 5
    (2.816, 0.487, (1.545, 55.99)),
    (-20.938, 0.465, None),
    (-7.824, 0.347, (1.535, 56.09)),
    (-2.096, 0.351, None),
    (-0.686, 0.295, (1.923, 18.9)),  # 10
    (-1.025, 0.03, None),
    (1.474, 1.006, (1.535, 56.09)),
    (1.553, 0.822, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1966, -1.4228e-01, 1.2867e-01, -2.1112e-01, 2.1982e-01, 5.9718e-02, -2.0014e-01, 3.9414e-02),
    3: (-1.7821, -1.4911e-01, 1.3141e-01, -5.2365e-02, -2.8772e-01, 1.8598e-01, 3.73e-01, -6.6595e-01),
    4: (4.3417, -8.7969e-02, 8.3778e-02, -1.7886e-01, -7.7747e-02, -1.2165e-01, -2.4391e-01, 1.613e-01),
    5: (-75.968, 1.3878e-01, 5.5413e-02, -2.6625e-02, -3.2453e-01, -2.3781e-01, 4.921e-01, 5.41e-02),
    6: (7.0634, -1.3818e-02, 2.202e-01, -4.1546e-01, -3.4964e-02, 2.2054e-01, 1.1215e-01, -2.4347e-01),
    7: (0.0, -8.0097e-02, -4.2115e-02, -4.4224e-02, 1.0823e-02, -1.111e-02, 2.5705e-02, -6.3914e-02),
    8: (2.5639, -1.3053e-01, -4.2653e-02, -3.9598e-02, -2.7959e-02, 3.9075e-02, 2.4321e-02, 4.9439e-03),
    9: (2.3229, -4.8227e-02, 2.0414e-02, -2.1248e-02, -1.4413e-02, 3.5179e-02, 3.9298e-02, -1.6195e-02),
    10: (-3.1114, -9.2033e-02, -4.2227e-03, -2.1585e-02, 1.0687e-02, 1.6789e-02, 2.7324e-04, -7.8764e-03),
    11: (-3.0347, -3.1786e-02, -1.5771e-02, 7.3989e-03, 2.541e-03, 9.7056e-04, 8.8625e-04, 3.8161e-05),
    12: (-9.281, -1.1522e-01, 1.7309e-02, 8.4515e-04, 1.1419e-04, -1.8072e-05, -2.5452e-05, 3.296e-06),
    13: (-4.179, -5.7827e-02, 1.3844e-02, -2.3312e-03, 1.7349e-04, 1.1926e-07, -9.6543e-07, 3.3004e-08),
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
