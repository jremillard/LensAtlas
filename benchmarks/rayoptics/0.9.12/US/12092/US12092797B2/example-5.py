"""US12092797B2/example-5: telephoto lens, 7 elements, 27 mm, f/3.73. RayOptics 0.9.12.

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
EPD = 27 / 3.73
HALF_FIELD = 5.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (7.7834, 1.1714, (1.55, 56.1)),
    (4.8694, 0.382, None),
    (5.8658, 1.2094, (1.66, 21.5)),
    (6.1191, 0.75, None),  # 5
    (5.5854, 3.0, (1.5, 81.6)),
    (-9.595, 0.2, None),
    (-19.6833, 2.0034, (1.55, 56.1)),
    (-49.2686, 0.4537, None),
    (-12.2428, 3.0, (1.64, 23.9)),  # 10
    (70.4905, 3.7858, None),
    (-20.2516, 3.0, (1.66, 21.5)),
    (-7.9899, 0.4853, None),
    (-9.9152, 0.6285, (1.55, 56.1)),
    (25.296, 7.2182, None),  # 15
    (0.0, 0.11, (1.62, 64.2)),
    (0.0, 0.6001, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -1.2631e-04, -1.5704e-05, -1.6258e-07, 1.0145e-08, 2.9317e-09, 0.0, 0.0, 0.0, 0.0),
    3: (-1.239, -2.4085e-04, -6.5513e-05, -3.0437e-06, 1.8407e-07, 4.4662e-09, 0.0, 0.0, 0.0, 0.0),
    4: (0.048, -7.8064e-04, -3.5066e-05, 1.6402e-06, 2.087e-07, -1.0207e-08, 0.0, 0.0, 0.0, 0.0),
    5: (0.473, -9.9492e-04, -9.7713e-06, 2.9504e-06, 4.6704e-07, -3.0404e-08, 8.0383e-10, 0.0, 0.0, 0.0),
    6: (-0.8351, -1.2362e-03, -4.2182e-05, -5.1624e-06, -1.568e-07, -2.3701e-08, 0.0, 0.0, 0.0, 0.0),
    7: (-20.628, -7.1418e-04, 1.4537e-05, -3.7218e-07, -3.599e-07, -5.331e-09, 0.0, 0.0, 0.0, 0.0),
    8: (-95.9149, -3.4551e-04, -5.1422e-05, 6.1184e-06, 2.3398e-06, -1.6582e-07, 0.0, 0.0, 0.0, 0.0),
    9: (99.0, -7.2973e-04, -1.3533e-04, -2.0117e-06, 2.236e-06, -1.7163e-07, 0.0, 0.0, 0.0, 0.0),
    10: (-14.6117, 1.146e-03, -5.6433e-05, -1.3608e-05, -1.4398e-06, 1.2306e-07, 0.0, 0.0, 0.0, 0.0),
    11: (99.0, 2.6731e-04, 8.7358e-06, -5.091e-06, -5.9827e-06, 8.8949e-07, -2.6629e-08, 0.0, 0.0, 0.0),
    12: (-5.9739, -2.1698e-03, 5.7645e-04, -1.015e-03, 9.1043e-04, -5.093e-04, 1.773e-04, -3.7281e-05, 4.3392e-06, -2.1407e-07),
    13: (-16.997, -4.3431e-03, 3.807e-03, -4.8878e-03, 3.838e-03, -1.8526e-03, 5.5076e-04, -9.8609e-05, 9.7378e-06, -4.0596e-07),
    14: (-99.0, -2.6932e-02, 1.5275e-02, -1.4395e-02, 1.0387e-02, -4.9206e-03, 1.4719e-03, -2.6838e-04, 2.7122e-05, -1.1572e-06),
    15: (-98.4658, -1.3882e-02, 4.5401e-03, -3.696e-03, 2.4449e-03, -1.0318e-03, 2.6897e-04, -4.2218e-05, 3.6474e-06, -1.3218e-07),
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
