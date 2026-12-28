"""US11624894B2/table-13: miniature camera lens, 7 elements, 4.334 mm, f/1.48. RayOptics 0.9.12.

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
EPD = 4.334 / 1.48
HALF_FIELD = 38.71

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.69, None),  # 1: stop
    (1.786, 0.994, (1.4975, 81.28)),
    (4.46, 0.124, None),
    (3.222, 0.25, (1.67, 19.39)),
    (2.994, 0.337, None),  # 5
    (6.766, 0.253, (1.5444, 55.95)),
    (11.042, 0.161, None),
    (-10.902, 0.363, (1.5444, 55.95)),
    (-15.486, 0.226, None),
    (3.365, 0.305, (1.6153, 25.96)),  # 10
    (2.608, 0.141, None),
    (3.018, 0.528, (1.5444, 55.95)),
    (-7.507, 0.334, None),
    (-36.272, 0.347, (1.5352, 56.11)),
    (1.787, 0.309, None),  # 15
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.308, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.18306, -2.8403e-03, 1.8908e-02, -4.3249e-02, 6.2232e-02, -5.5311e-02, 3.0044e-02, -9.6194e-03, 1.6223e-03, -1.1485e-04),
    3: (2.8507, -6.3961e-02, 3.0704e-02, -5.0304e-02, 9.9149e-02, -1.3055e-01, 1.0589e-01, -5.2137e-02, 1.4316e-02, -1.6807e-03),
    4: (4.0855, -1.0995e-01, 4.03e-02, -1.291e-01, 3.8018e-01, -5.8949e-01, 5.4364e-01, -3.0183e-01, 9.3434e-02, -1.2375e-02),
    5: (-1.7202, -3.6028e-02, -1.8444e-02, 1.5729e-01, -4.8866e-01, 1.1112e+00, -1.5567e+00, 1.2856e+00, -5.7609e-01, 1.0884e-01),
    6: (-20.103, -1.3195e-02, 2.2439e-02, -2.1334e-01, 5.2101e-01, -7.987e-01, 6.9927e-01, -3.1329e-01, 3.7298e-02, 1.1506e-02),
    7: (-73.231, 4.482e-03, -6.2774e-02, 6.1717e-02, -1.1662e-02, -1.4498e-01, 2.4465e-01, -1.8891e-01, 7.3314e-02, -1.1182e-02),
    8: (53.993, -4.0714e-02, 1.877e-02, -2.7646e-01, 7.6394e-01, -1.1089e+00, 9.5355e-01, -4.7086e-01, 1.2268e-01, -1.3065e-02),
    9: (81.662, -7.0805e-02, 6.1518e-02, -3.8357e-01, 8.015e-01, -9.3034e-01, 6.5576e-01, -2.7249e-01, 6.1061e-02, -5.6867e-03),
    10: (0.99528, -8.8572e-02, 1.2558e-01, -2.704e-01, 3.5345e-01, -3.2027e-01, 1.8892e-01, -6.7728e-02, 1.3094e-02, -1.0261e-03),
    11: (-3.6594, -8.1267e-02, -1.2688e-02, 9.8743e-02, -1.3835e-01, 9.5093e-02, -3.7034e-02, 8.3119e-03, -1.0009e-03, 5.0019e-05),
    12: (-36.811, 1.7079e-01, -3.8038e-01, 3.9049e-01, -3.001e-01, 1.5534e-01, -4.969e-02, 9.3277e-03, -9.3906e-04, 3.9049e-05),
    13: (-7.6246, 1.5552e-01, -1.5638e-01, 4.7073e-02, -2.6608e-03, -1.4436e-03, 3.3204e-04, -2.7887e-05, 8.5775e-07, -1.0215e-09),
    14: (98.488, -2.3107e-01, 1.308e-01, -6.2894e-02, 2.5777e-02, -7.0682e-03, 1.2033e-03, -1.2287e-04, 6.9246e-06, -1.6621e-07),
    15: (-12.973, -1.0737e-01, 3.0081e-02, 6.1109e-04, -3.3992e-03, 1.1795e-03, -2.0718e-04, 2.0448e-05, -1.0655e-06, 2.2558e-08),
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
