"""US12730283B2/embodiment-3: miniature camera lens, 7 elements, 8.477 mm, f/1.75. RayOptics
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
EPD = 8.477 / 1.75
HALF_FIELD = 42.115

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.101, None),  # 1: stop
    (3.614, 1.06, (1.4959, 81.65)),
    (12.951, 0.33, None),
    (12.055, 0.293, (1.67, 19.39)),
    (9.984, 0.78, None),  # 5
    (-31.333, 0.31, (1.67, 19.39)),
    (108.769, 0.034, None),
    (36.361, 0.723, (1.5444, 55.82)),
    (-22.787, 0.868, None),
    (25.539, 1.119, (1.5661, 37.71)),  # 10
    (13.832, 0.33, None),
    (5.37, 0.685, (1.5444, 55.82)),
    (-69.055, 1.14, None),
    (10.46, 0.684, (1.5346, 55.69)),
    (2.431, 0.35, None),  # 15
    (0.0, 0.31, (1.5168, 64.17)),
    (0.0, 1.183, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (0.032017, -1.3919e-04, -1.7191e-04, 2.7069e-04, -2.1348e-04, 9.205e-05, -2.2512e-05, 2.9005e-06, -1.5308e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (9.5813, -2.4146e-03, -5.746e-04, 1.3597e-03, -1.2131e-03, 6.3623e-04, -2.0228e-04, 3.8156e-05, -3.892e-06, 1.6339e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (2.584, -5.8584e-03, 1.713e-03, -4.3551e-04, 2.8687e-04, -1.0891e-04, 2.4686e-05, -3.1641e-06, 2.9428e-07, -1.9155e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-3.481, -4.1223e-03, 1.2165e-03, -1.469e-04, 8.5422e-05, -3.9432e-05, 1.5016e-05, -4.2473e-06, 7.9082e-07, -5.8636e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (25.005, -6.2678e-03, -7.6923e-03, 3.421e-03, -1.2283e-03, 2.9215e-04, -4.6553e-05, 5.3352e-06, -3.1237e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1776.0, 1.0054e-03, -1.0832e-02, 2.7692e-03, 8.8097e-04, -9.004e-04, 3.0503e-04, -5.4241e-05, 5.12e-06, -2.0439e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (201.6, -1.9856e-03, -3.6921e-03, -1.0992e-05, 1.6323e-03, -9.562e-04, 2.6979e-04, -4.2455e-05, 3.5796e-06, -1.2612e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-8.5607, -1.4308e-02, 1.2914e-03, 9.1736e-04, -1.0073e-03, 4.7636e-04, -1.2857e-04, 2.0331e-05, -1.7702e-06, 6.6072e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (32.126, -1.4136e-02, 4.1401e-03, -7.6234e-03, 9.3477e-03, -7.0196e-03, 3.4281e-03, -1.1295e-03, 2.5225e-04, -3.6966e-05, 3.1616e-06, -8.1172e-08, -1.1817e-08, 1.2194e-09, -3.664e-11),
    11: (5.6579, -1.0445e-03, -2.2764e-02, 1.5677e-02, -6.6702e-03, 1.9848e-03, -4.2494e-04, 6.5817e-05, -7.3334e-06, 5.788e-07, -3.1413e-08, 1.1093e-09, -2.2822e-11, 2.0613e-13, 0.0),
    12: (-0.9694, 3.5042e-02, -3.0032e-02, 1.4393e-02, -5.1664e-03, 1.375e-03, -2.7587e-04, 4.259e-05, -5.1171e-06, 4.7571e-07, -3.3383e-08, 1.694e-09, -5.8132e-11, 1.1984e-12, -1.115e-14),
    13: (171.49, 3.9972e-02, -1.501e-02, 4.2972e-03, -1.1486e-03, 2.4298e-04, -3.698e-05, 3.9219e-06, -2.8409e-07, 1.3512e-08, -3.7743e-10, 3.5125e-12, 1.2356e-13, -4.2641e-15, 4.083e-17),
    14: (-0.49775, -4.7641e-02, 4.275e-03, 9.8933e-04, -4.8421e-04, 1.0053e-04, -1.281e-05, 1.0967e-06, -6.5671e-08, 2.7962e-09, -8.4537e-11, 1.7776e-12, -2.4755e-14, 2.0551e-16, -7.7059e-19),
    15: (-0.98856, -6.2213e-02, 1.3654e-02, -2.4722e-03, 3.4804e-04, -3.7293e-05, 3.02e-06, -1.8406e-07, 8.3964e-09, -2.8401e-10, 7.0045e-12, -1.2225e-13, 1.4297e-15, -1.005e-17, 3.2097e-20),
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
