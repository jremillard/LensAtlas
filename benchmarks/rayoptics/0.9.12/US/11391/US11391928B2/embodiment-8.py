"""US11391928B2/embodiment-8: telephoto lens, 6 elements, 28 mm, f/3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 28 / 3.3
HALF_FIELD = 10.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.562, 1.626, (1.545, 56.1)),  # 1
    (31.985, 1.195, None),
    (0.0, -0.5, None),  # 3: stop
    (9.247, 0.941, (1.679, 18.4)),
    (5.357, 0.388, None),  # 5
    (10.218, 0.55, (1.53, 55.8)),
    (8.189, 1.071, None),
    (20.257, 2.4, (1.544, 56)),
    (-355.852, 0.1, None),
    (19.61, 0.85, (1.686, 18.4)),  # 10
    (47.131, 0.224, None),
    (4.331, 0.859, (1.566, 37.4)),
    (3.464, 12.0, None),
    (0.0, 0.452, (1.517, 64.2)),
    (0.0, 4.942, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.42241, 3.5608e-04, -1.8157e-05, 3.1593e-06, -1.6856e-07, 4.8522e-09, -3.4396e-11, 0.0),
    2: (45.135, 6.9174e-04, 6.6457e-05, -1.6752e-06, -2.7553e-07, 2.2465e-08, -4.7469e-10, 0.0),
    4: (-1.3165, -4.1663e-03, 7.0412e-04, -7.5149e-05, 4.5862e-06, -1.4463e-07, 1.8553e-09, 0.0),
    5: (-0.12129, -7.1643e-03, 1.4633e-03, -2.0384e-04, 1.5535e-05, -5.9024e-07, 8.6952e-09, 0.0),
    6: (1.1536, -1.1131e-03, 6.9067e-04, -1.0895e-04, 8.1005e-06, -2.356e-07, -1.3435e-09, 1.2726e-10),
    7: (0.28222, -8.2411e-05, -2.6651e-05, 2.447e-06, 4.0858e-09, -1.3765e-08, 2.7729e-10, 0.0),
    8: (16.37, 6.3481e-04, 3.243e-05, -1.5517e-06, -2.4473e-08, 8.4743e-09, -4.1511e-10, 0.0),
    9: (-90.0, 1.8573e-03, 5.6731e-05, -2.0636e-05, 3.9413e-06, -3.7238e-07, 2.0005e-08, -4.765e-10),
    10: (18.937, 2.5672e-03, -5.107e-04, 7.0937e-05, -7.3238e-06, 4.6255e-07, -1.2803e-08, 7.0931e-11),
    11: (-69.223, 2.3375e-03, -6.5584e-04, 1.1903e-04, -1.4905e-05, 1.1392e-06, -4.3523e-08, 6.3307e-10),
    12: (-4.761, -9.2746e-04, -5.3788e-04, 9.3847e-05, -1.1745e-05, 1.0147e-06, -4.7015e-08, 8.4764e-10),
    13: (-2.9969, -2.3981e-03, -1.3117e-05, -3.3792e-06, 1.3103e-06, -7.8594e-08, 5.2329e-10, 3.9991e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
