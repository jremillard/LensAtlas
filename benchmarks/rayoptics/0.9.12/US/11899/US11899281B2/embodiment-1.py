"""US11899281B2/embodiment-1: wide-angle lens, 7 elements, 4.4 mm, f/1.88. RayOptics 0.9.12.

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
EPD = 4.4 / 1.88
HALF_FIELD = 51.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-13.3669, 0.3502, (1.65, 23.53)),  # 1
    (-9.514, 0.04, None),
    (2.6868, 0.5109, (1.55, 56.11)),
    (4.2168, 0.1567, None),
    (0.0, 0.2202, None),  # 5: stop
    (15.5893, 0.5891, (1.55, 56.11)),
    (-6.0343, 0.3909, None),
    (-4.2473, 0.4399, (1.68, 19.25)),
    (-12.8183, 0.3628, None),
    (-7.1132, 0.7936, (1.55, 56.11)),  # 10
    (-1.7523, 0.01, None),
    (111.2178, 0.6, (1.67, 20.37)),
    (9.1714, 0.3897, None),
    (1.7882, 0.56, (1.53, 55.87)),
    (1.0934, 0.8099, None),  # 15
    (0.0, 0.21, (1.52, 64.17)),
    (0.0, 0.4013, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-95.0, 1.905e-02, 2.7201e-04, -9.8131e-04, 4.307e-04, -7.4331e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-95.0, 2.8303e-02, -1.1794e-03, -5.0756e-04, 7.5537e-04, -1.7796e-04, 0.0, 0.0, 0.0, 0.0),
    3: (-1.2831, 2.7064e-03, -1.768e-02, 3.8132e-02, -5.4951e-02, 4.355e-02, -1.8077e-02, 3.1657e-03, 0.0, 0.0),
    4: (-52.3298, 3.6584e-02, -9.1771e-02, 1.1953e-01, -1.2835e-01, 9.7366e-02, -4.3384e-02, 8.9052e-03, 0.0, 0.0),
    6: (-93.5821, -2.4924e-02, 3.4395e-03, -4.7643e-02, 9.9075e-02, -1.2016e-01, 8.4775e-02, -3.1738e-02, 4.9355e-03, 0.0),
    7: (16.6054, -3.8125e-02, 5.8806e-03, -5.1176e-02, 9.95e-02, -1.1e-01, 7.1963e-02, -2.5573e-02, 3.7982e-03, 0.0),
    8: (6.2168, -8.9961e-02, 5.811e-02, -1.5929e-01, 2.5728e-01, -2.7062e-01, 1.9684e-01, -9.2037e-02, 2.4328e-02, -2.7134e-03),
    9: (26.0596, -7.5962e-02, 7.3692e-02, -9.0669e-02, 7.0023e-02, -3.3597e-02, 1.011e-02, -1.7669e-03, 1.3526e-04, 2.0521e-06),
    10: (11.2594, -8.8807e-02, 1.7029e-01, -1.4507e-01, 7.3092e-02, -2.2318e-02, 3.6937e-03, -1.7331e-04, -3.6689e-05, 4.5046e-06),
    11: (-2.9333, -2.7462e-02, 4.8371e-02, -4.3015e-02, 2.2157e-02, -6.4095e-03, 9.1906e-04, -2.6559e-05, -7.9555e-06, 6.7279e-07),
    12: (95.0, 1.2183e-01, -8.0709e-02, 2.575e-02, -4.9618e-03, 5.7384e-04, -4.218e-05, 2.5507e-06, -1.4435e-07, 4.3934e-09),
    13: (0.5962, 9.5135e-02, -6.9531e-02, 2.4069e-02, -5.3251e-03, 7.8592e-04, -7.7085e-05, 4.8209e-06, -1.7337e-07, 2.7167e-09),
    14: (-7.873, -2.7673e-02, -1.8679e-02, 8.3315e-03, -1.5247e-03, 1.5926e-04, -1.018e-05, 3.9441e-07, -8.5158e-09, 7.8626e-11),
    15: (-3.5656, -4.0948e-02, 4.6734e-03, 2.2449e-05, -6.4986e-05, 7.2317e-06, -3.4139e-07, 4.9822e-09, 1.2912e-10, -3.8108e-12),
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
