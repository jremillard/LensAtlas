"""US11262540B2/embodiment-13: miniature camera lens, 8 elements, 5.63 mm, f/1.48. RayOptics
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
STOP = 3
EPD = 5.63 / 1.48
HALF_FIELD = 20.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.066, 1.264, (1.545, 56)),  # 1
    (-12.844, -0.013, None),
    (0.0, 0.053, None),  # 3: stop
    (11.975, 0.17, (1.65, 21.5)),
    (3.904, 0.309, None),  # 5
    (8.996, 0.16, (1.582, 30.2)),
    (2.856, 0.45, None),
    (0.0, -0.4, None),
    (2.402, 0.565, (1.53, 55.8)),
    (3.317, 0.739, None),  # 10
    (14.137, 0.203, (1.584, 28.2)),
    (-5.873, 0.035, None),
    (-14.09, 0.409, (1.614, 26)),
    (10.269, 0.648, None),
    (-3.258, 0.18, (1.534, 55.9)),  # 15
    (-18.793, 0.04, None),
    (12.127, 0.389, (1.669, 19.5)),
    (9.861, 0.3, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.257, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.53196, 3.1358e-03, 3.5379e-03, -3.6714e-03, 1.9702e-03, -5.8353e-04, 6.4154e-05, 0.0),
    2: (41.035, 1.7459e-02, 2.9914e-03, -7.8525e-03, 4.2343e-03, -9.8604e-04, 9.1477e-05, 0.0),
    4: (48.091, -7.132e-02, 1.3716e-01, -9.5564e-02, 3.3222e-02, -4.586e-03, 5.3819e-06, 0.0),
    5: (-15.333, -7.6403e-02, 1.8245e-01, -1.0486e-01, 1.9384e-02, 5.0736e-03, -1.484e-03, 0.0),
    6: (-16.409, 4.8029e-04, 7.8521e-02, -1.2843e-01, 8.5984e-02, -2.6528e-02, 3.4764e-03, 0.0),
    7: (-6.2126, 1.4696e-01, -7.5349e-02, -4.6673e-02, 7.8585e-02, -3.1847e-02, 3.8198e-03, 0.0),
    9: (0.55612, 4.8286e-02, -8.1591e-02, 7.0165e-02, -2.1655e-02, 1.8103e-03, 0.0, 0.0),
    10: (-2.2694, -5.1856e-02, -5.5715e-03, 2.6842e-02, -2.1859e-02, 5.0126e-03, 0.0, 0.0),
    11: (-3.866, -7.8773e-02, -3.8407e-02, -2.9826e-01, 3.3801e-01, -1.2889e-01, 1.6785e-02, 0.0),
    12: (11.748, 4.8491e-02, -6.8719e-02, -1.9097e-01, 2.7884e-01, -1.0422e-01, 1.0352e-02, 0.0),
    13: (59.898, -3.4647e-02, 1.5665e-02, 3.0222e-02, -6.0168e-02, 3.9326e-02, -8.5761e-03, 0.0),
    14: (-82.8, -1.2983e-01, 6.9287e-02, -4.2653e-02, 1.5587e-03, 6.9947e-03, -1.6368e-03, 0.0),
    15: (-28.287, -1.7535e-01, -6.6445e-02, 2.8817e-01, -2.9961e-01, 1.4584e-01, -3.3394e-02, 2.9151e-03),
    16: (17.904, 1.5339e-01, -4.4875e-01, 4.7524e-01, -2.8583e-01, 9.9748e-02, -1.8732e-02, 1.4646e-03),
    17: (35.002, 6.785e-02, -1.5383e-01, 7.6537e-02, -1.1987e-02, -1.1173e-03, 5.3377e-04, -4.5657e-05),
    18: (-82.36, -1.0542e-01, 1.1855e-01, -1.1744e-01, 6.1765e-02, -1.6539e-02, 2.2172e-03, -1.2023e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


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
