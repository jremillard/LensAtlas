"""US10310234B1/embodiment-2: miniature camera lens, 7 elements, 3.864 mm, f/2.15. RayOptics
0.9.12.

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
EPD = 3.864 / 2.15
HALF_FIELD = 37.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (4.561, 0.21, (1.6613, 20.37)),
    (3.666, 0.025, None),
    (2.281, 0.614, (1.5352, 56.09)),
    (-7.225, 0.573, None),  # 5
    (-4.364, 0.21, (1.6397, 23.53)),
    (-12.349, 0.293, None),
    (-3.274, 0.428, (1.6613, 20.37)),
    (-4.242, 0.222, None),
    (-2.5, 0.472, (1.755, 51.16)),  # 10
    (-1.179, 0.035, None),
    (5.567, 0.483, (1.5352, 56.09)),
    (2.792, 0.05, None),
    (2.401, 0.335, (1.6613, 20.37)),
    (1.15, 0.788, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.9439e-02, 2.2297e-02, -6.0018e-03, -5.5754e-02, 7.1727e-02, 2.0085e-02, -4.2845e-02),
    3: (0.0, -2.3766e-02, -6.7329e-02, 7.1543e-02, -5.2426e-03, -4.6588e-03, 0.0, 0.0),
    4: (0.38966, 4.3183e-02, -1.3205e-01, 1.0047e-01, 3.4088e-02, -1.1555e-01, 1.1463e-03, 4.239e-02),
    5: (0.0, -4.7719e-02, 3.7326e-02, -1.7812e-01, 1.5938e-01, 3.2746e-02, -1.7799e-01, 9.1835e-02),
    6: (0.0, -7.816e-02, -2.5891e-03, -5.7782e-02, 1.8213e-02, 2.8016e-03, 3.6673e-02, -8.2701e-03),
    7: (0.0, -3.2943e-02, 2.6255e-02, -3.532e-02, 5.172e-03, 4.1958e-03, -7.1481e-04, 2.1659e-03),
    8: (6.5037, -3.4879e-02, 3.7219e-02, 3.8542e-02, -2.034e-02, -8.2143e-03, 3.6171e-03, 1.7847e-03),
    9: (5.8374, -8.8703e-02, 3.5481e-02, -1.3626e-02, 1.414e-02, 3.29e-03, -5.96e-03, 1.3642e-03),
    10: (0.2826, -5.5674e-03, 2.4034e-02, -2.4593e-03, -1.1935e-03, 6.7502e-04, -3.4536e-04, -7.1813e-05),
    11: (-3.4414, -3.4277e-02, 3.7299e-02, -6.0332e-03, -3.6945e-04, -3.4594e-04, 4.7819e-05, 0.0),
    12: (0.0, -1.3548e-02, 1.1675e-03, -4.3008e-04, -1.233e-04, 3.503e-05, 9.0413e-07, -3.5487e-07),
    13: (-14.208, -8.7577e-03, -2.5448e-03, 3.7763e-05, -8.51e-05, 2.0284e-05, 5.4183e-07, -2.0091e-07),
    14: (-2.3148, -4.9111e-02, 5.175e-03, 2.4257e-05, 7.6238e-06, -2.505e-06, -6.4576e-07, 4.5078e-08),
    15: (-4.8714, -2.1433e-02, 2.5217e-03, -7.777e-05, 1.5857e-05, -9.3973e-07, -5.9281e-07, 5.096e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
