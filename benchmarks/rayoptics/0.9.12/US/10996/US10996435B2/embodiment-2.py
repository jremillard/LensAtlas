"""US10996435B2/embodiment-2: miniature camera lens, 7 elements, 4.215 mm, f/1.55. RayOptics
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
STOP = 5
EPD = 4.215 / 1.55
HALF_FIELD = 39.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.2446, 0.5553, (1.546, 56.11)),  # 1
    (18.3608, 0.0234, None),
    (11.4867, 0.4404, (1.546, 56.11)),
    (-11.4458, 0.02, None),
    (0.0, 0.02, None),  # 5: stop
    (3.8702, 0.24, (1.666, 20.37)),
    (1.9354, 0.3989, None),
    (12.1348, 0.4949, (1.532, 51.65)),
    (-15.0024, 0.4505, None),
    (-4.1451, 0.5589, (1.583, 42.58)),  # 10
    (-1.8276, 0.02, None),
    (18.8668, 0.4686, (1.666, 20.37)),
    (-27.6644, 0.2105, None),
    (-3.4925, 0.36, (1.546, 56.11)),
    (2.6003, 0.7662, None),  # 15
    (0.0, 0.21, (1.516, 56.11)),
    (0.0, 0.0513, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.201, -3.2744e-02, 5.2795e-03, -4.0845e-02, 2.3395e-02, -3.7972e-03, 0.0, 0.0),
    2: (-12.3568, -1.0276e-01, 8.093e-02, -4.114e-02, 1.1343e-02, -9.2288e-04, 0.0, 0.0),
    3: (1.6985, -3.0318e-02, 8.5611e-02, -4.5254e-02, 2.5016e-02, -1.3134e-02, 6.8995e-04, 7.1454e-04),
    4: (15.0379, 1.7198e-01, -3.0749e-01, 3.7568e-01, -3.5768e-01, 2.14e-01, -6.966e-02, 9.3903e-03),
    6: (-0.3894, 5.1565e-03, -1.3411e-01, 1.9716e-01, -1.7668e-01, 1.0342e-01, -2.9897e-02, 3.0968e-03),
    7: (1.2054, -1.5515e-01, 1.7176e-01, -3.0974e-01, 4.3068e-01, -3.6927e-01, 1.7425e-01, -3.4166e-02),
    8: (15.5483, -3.9879e-02, -5.419e-04, -5.3243e-02, 9.157e-02, -9.3519e-02, 4.1796e-02, -6.3416e-03),
    9: (-48.6026, -2.8816e-02, -4.4221e-02, 7.3521e-02, -1.3197e-01, 1.1686e-01, -5.4277e-02, 1.0384e-02),
    10: (0.0, 4.4885e-03, -2.2993e-02, 2.1724e-03, -7.9266e-04, -5.1539e-04, 1.2674e-04, 7.7229e-05),
    11: (-0.1751, 6.1058e-03, 4.443e-02, -7.2505e-02, 6.4463e-02, -2.6071e-02, 4.9226e-03, -3.5114e-04),
    12: (-18.0548, -5.6433e-02, 1.019e-02, -7.9295e-02, 8.3119e-02, -3.7696e-02, 8.0404e-03, -6.5164e-04),
    13: (50.6941, 5.9374e-02, -9.221e-02, 3.1418e-02, -8.762e-04, -2.202e-03, 5.4416e-04, -4.0327e-05),
    14: (-0.8537, 2.9031e-03, -9.1316e-03, 5.1819e-03, -9.9623e-04, 8.6355e-05, -2.8932e-06, 0.0),
    15: (-3.8107, -1.1045e-01, 5.2874e-02, -1.6298e-02, 3.1585e-03, -3.77e-04, 2.5025e-05, -6.9702e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
