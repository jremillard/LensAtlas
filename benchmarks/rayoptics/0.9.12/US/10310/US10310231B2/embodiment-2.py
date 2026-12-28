"""US10310231B2/embodiment-2: miniature camera lens, 7 elements, 3.906 mm, f/2.19. RayOptics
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
EPD = 3.906 / 2.19
HALF_FIELD = 37.395

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.25, None),  # 1: stop
    (1.144, 0.23, (1.6613, 20.37)),
    (0.918, 0.106, None),
    (1.534, 0.553, (1.5352, 56.09)),
    (5.874, 0.219, None),  # 5
    (4.87, 0.387, (1.8014, 45.45)),
    (128.104, 0.4, None),
    (-2.596, 0.863, (1.6509, 21.52)),
    (-7.238, 0.055, None),
    (-3.747, 0.756, (1.5352, 56.09)),  # 10
    (-1.1, 0.03, None),
    (4.363, 0.259, (1.713, 53.94)),
    (2.775, 0.05, None),
    (1.64, 0.32, (1.6613, 20.37)),
    (0.919, 0.582, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.4486, -2.3473e-02, 9.5963e-03, 9.4196e-03, -8.7754e-02, 1.4998e-02, -1.9647e-02, 2.7324e-02),
    3: (-2.0375, 3.4759e-02, -3.7738e-02, 6.746e-03, -5.9823e-02, -1.2077e-01, 5.6194e-02, 5.4789e-02),
    4: (-2.3419, -2.7469e-02, 3.6584e-02, 1.1119e-02, 3.033e-02, 8.3802e-02, 9.4045e-03, -6.73e-02),
    5: (-29.92, -8.3739e-02, 7.6324e-02, -3.377e-02, 2.0902e-01, 1.2729e-01, -8.1224e-03, 1.0209e-01),
    6: (-12.196, -6.3109e-02, -3.7914e-02, 7.9255e-02, 3.5223e-02, 1.3266e-02, 2.2785e-02, -4.3016e-02),
    7: (0.0, -8.11e-02, -3.4697e-02, -2.021e-02, 6.8056e-02, -9.538e-03, -1.1956e-02, -7.9087e-03),
    8: (5.5407, -7.4081e-02, -2.462e-02, 4.0424e-02, -4.0806e-02, 4.4552e-02, 5.6968e-02, -4.2728e-02),
    9: (15.592, -6.2449e-02, 3.4623e-02, -1.1011e-02, 2.8564e-03, -5.4316e-04, -6.7336e-05, 1.5048e-04),
    10: (2.5744, 1.8633e-02, 2.0438e-02, -6.895e-03, -1.1141e-03, -7.9734e-05, 1.7181e-04, 2.9936e-05),
    11: (-4.5044, -3.7847e-02, 3.0892e-02, -5.896e-03, -8.742e-05, 1.078e-04, 2.4862e-05, -8.1176e-06),
    12: (0.0, -2.8658e-02, 7.5738e-04, 2.7008e-04, 2.1339e-05, -6.1202e-06, -1.8541e-07, 7.6959e-08),
    13: (-3.7346, -1.7006e-02, -1.8075e-03, 6.1738e-04, -8.232e-05, -7.2791e-07, 5.5041e-07, 6.2197e-08),
    14: (-4.6376, -4.145e-02, 4.2458e-03, -2.3494e-04, 1.7636e-05, 4.5479e-06, -8.9022e-07, 2.5863e-08),
    15: (-4.6106, -3.4388e-02, 3.3428e-03, 2.6158e-05, -5.4927e-06, -2.4775e-06, 4.6806e-07, -3.505e-08),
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
