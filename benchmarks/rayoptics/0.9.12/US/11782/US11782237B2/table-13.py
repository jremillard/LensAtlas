"""US11782237B2/table-13: camera lens, 6 elements, 12.813 mm, f/2.46. RayOptics 0.9.12.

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
EPD = 12.813 / 2.46
HALF_FIELD = 30.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -3.299, None),  # 1: stop
    (10.439, 0.89, (1.5444, 55.82)),
    (-8.027, 0.03, None),
    (8.682, 0.441, (1.64, 23.54)),
    (4.844, 0.206, None),  # 5
    (-9.074, 0.542, (1.5444, 55.82)),
    (-1823.907, 0.218, None),
    (36.174, 0.32, (1.64, 23.54)),
    (21.373, 0.477, None),
    (9.219, 1.372, (1.5444, 55.82)),  # 10
    (-13.199, 7.105, None),
    (-13.742, 1.658, (1.5444, 55.82)),
    (12.003, 1.34, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (2.7587, -2.6926e-03, -4.5843e-05, -2.0137e-04, 7.6544e-05, -1.5455e-05, 8.7503e-07, 1.8123e-07, -3.2396e-08, 1.5435e-09),
    3: (-3.2503, 6.6547e-03, -1.4639e-03, 3.1547e-04, -1.3629e-04, 3.8104e-05, -6.6553e-06, 7.4471e-07, -5.0282e-08, 1.5687e-09),
    4: (-31.335, -9.6287e-03, -1.68e-03, 1.97e-03, -9.9888e-04, 2.9047e-04, -5.0164e-05, 5.1325e-06, -2.8877e-07, 6.9013e-09),
    5: (-9.709, -7.564e-03, -2.2718e-03, 2.2215e-03, -1.1296e-03, 3.502e-04, -6.6015e-05, 7.4188e-06, -4.5729e-07, 1.188e-08),
    6: (2.6204, 3.4444e-02, -9.822e-03, 3.1056e-03, -8.2513e-04, 1.7326e-04, -2.6991e-05, 2.8051e-06, -1.6746e-07, 4.2514e-09),
    7: (-105.0, 1.8615e-02, -4.886e-03, 9.9566e-04, -5.1951e-05, -2.2362e-05, 4.2186e-06, -2.352e-07, 1.6576e-09, -1.461e-19),
    8: (-99.0, -1.6511e-02, 9.8276e-03, -3.0454e-03, 6.8324e-04, -1.0575e-04, 9.5521e-06, -3.6583e-07, -1.0375e-10, -2.2756e-20),
    9: (-98.966, -1.8605e-02, 1.0348e-02, -2.9519e-03, 6.0613e-04, -8.7176e-05, 7.566e-06, -2.9044e-07, 4.4566e-10, 4.2753e-21),
    10: (6.3285, -5.169e-03, 2.1178e-03, -4.4668e-04, 7.6122e-05, -9.3427e-06, 7.2938e-07, -3.117e-08, 4.2076e-10, 6.0994e-12),
    11: (-11.999, 1.6365e-03, 1.3064e-04, 7.3858e-05, -1.2123e-05, 1.657e-06, -1.1103e-07, 2.3112e-09, 0.0, 0.0),
    12: (-4.7854, -3.5902e-03, 1.078e-04, -3.0086e-06, 1.2904e-07, -3.307e-09, 6.0373e-11, -6.7828e-13, 0.0, 0.0),
    13: (-6.4119, -2.183e-03, 1.1057e-04, -5.4716e-06, 2.2951e-07, -7.3346e-09, 1.6443e-10, -2.4e-12, 2.0442e-14, -7.6956e-17),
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
