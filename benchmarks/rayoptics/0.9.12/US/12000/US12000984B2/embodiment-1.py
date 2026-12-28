"""US12000984B2/embodiment-1: miniature camera lens, 8 elements, 8.963 mm, f/2. RayOptics 0.9.12.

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
EPD = 8.963 / 2
HALF_FIELD = 21.14

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.793, None),  # 1: stop
    (3.094, 1.043, (1.5444, 55.82)),
    (11.055, 0.122, None),
    (-97.929, 0.27, (1.64, 23.54)),
    (41.152, 0.07, None),  # 5
    (6.523, 0.768, (1.5444, 55.82)),
    (-36.624, 0.242, None),
    (13616.122, 0.388, (1.661, 20.53)),
    (4.424, 0.561, None),
    (20.691, 0.535, (1.64, 23.54)),  # 10
    (462.88, 0.798, None),
    (-18.764, 0.526, (1.661, 20.53)),
    (-8.059, 0.81, None),
    (-8.835, 0.5, (1.5444, 55.82)),
    (-5.171, 0.247, None),  # 15
    (-30.845, 0.608, (1.5444, 55.82)),
    (3.803, 0.575, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 1.081, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.41524, 3.9889e-04, -4.6105e-04, 3.3466e-04, -1.6896e-04, 4.0941e-05, -6.5423e-06, 5.4461e-07, -1.8177e-08, 4.2004e-10),
    3: (-3.4509, 8.637e-03, -1.0667e-02, 6.0005e-03, -1.9663e-03, 4.0438e-04, -5.2111e-05, 3.8217e-06, -1.3223e-07, 1.8129e-09),
    4: (375.98, 2.3805e-02, -1.7776e-02, 1.1719e-02, -4.2947e-03, 9.7127e-04, -1.3019e-04, 9.468e-06, -3.21e-07, 2.1953e-09),
    5: (345.15, 3.5569e-03, 2.9952e-03, 8.1836e-04, -7.3682e-04, 2.2332e-04, -3.1254e-05, 2.0758e-06, -4.6434e-08, -1.4659e-08),
    6: (-5.2791, -1.1695e-02, 1.5075e-02, -7.8221e-03, 2.6343e-03, -5.8802e-04, 8.3673e-05, -6.3085e-06, 1.3327e-07, 5.0161e-09),
    7: (242.3, 1.4937e-02, -9.7775e-03, 4.0733e-03, -1.3953e-03, 3.2929e-04, -4.1048e-05, 1.9167e-06, -7.1749e-08, 2.214e-08),
    8: (152.95, 6.3271e-03, -1.3394e-02, 9.2276e-03, -3.3502e-03, 6.616e-04, -3.7323e-05, -1.198e-05, 2.3119e-06, -1.1008e-07),
    9: (-3.5288, -5.9226e-04, -3.17e-03, 6.1967e-03, -2.2464e-03, 3.4672e-04, 7.1598e-05, -3.8907e-05, 5.5419e-06, -2.7425e-07),
    10: (53.725, -6.7616e-03, -1.7313e-03, 1.7666e-03, -1.0698e-03, 6.325e-04, -2.0022e-04, 3.4469e-05, -2.4137e-06, -2.6295e-08),
    11: (996.14, -5.2509e-03, -2.1686e-03, -7.4829e-04, 5.7735e-04, -2.0964e-04, 6.1125e-05, -1.062e-05, 6.1464e-07, 4.0868e-08),
    12: (88.784, -8.2357e-03, -9.5648e-04, -7.6923e-04, -1.5368e-03, 1.1017e-03, -3.2649e-04, 4.5681e-05, -2.0726e-06, 4.3773e-08),
    13: (5.4166, -8.6718e-03, 9.7347e-04, -1.3822e-03, -2.9504e-04, 3.5837e-04, -1.0223e-04, 1.4366e-05, -1.2364e-06, 9.2522e-08),
    14: (2.8527, 9.4306e-03, -9.0319e-03, 4.5649e-03, -2.7043e-03, 9.677e-04, -1.8585e-04, 1.7442e-05, -7.2468e-07, 2.2601e-08),
    15: (-44.055, 1.1808e-02, 3.1385e-03, -4.3133e-03, 1.5011e-03, -2.6922e-04, 2.6098e-05, -1.3201e-06, 2.934e-08, 1.1716e-10),
    16: (123.04, -1.7118e-02, 5.4913e-03, -1.5628e-03, 3.5029e-04, -4.7606e-05, 3.5227e-06, -1.4108e-07, 2.5736e-09, 1.3126e-10),
    17: (-19.815, -2.1883e-02, 3.7617e-03, -7.6571e-04, 1.1695e-04, -1.2247e-05, 7.6911e-07, -2.402e-08, 1.1515e-09, -8.6517e-11),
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
