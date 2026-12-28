"""US12085695B2/embodiment-3: miniature camera lens, 10 elements, 8.26 mm, f/1.63. RayOptics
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
EPD = 8.26 / 1.63
HALF_FIELD = 39.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.915216, 0.487, (1.545, 56)),  # 1
    (5.487495, 0.089, None),
    (5.888893, 0.928, (1.545, 56)),
    (20.389463, -0.024, None),
    (0.0, 0.421, None),  # 5: stop
    (69.39936, 0.28, (1.669, 19.5)),
    (10.942615, 0.324, None),
    (6.513914, 0.655, (1.544, 56)),
    (103.549206, 0.035, None),
    (0.0, 0.512, None),  # 10
    (-5.4651, 0.18, (1.566, 37.4)),
    (-6.0515, 0.353, None),
    (-41.161588, 0.329, (1.66, 20.4)),
    (-5.9845, 0.05, None),
    (-6.017, 0.274, (1.66, 20.4)),  # 15
    (20.690559, 0.201, None),
    (-8.922722, 0.693, (1.544, 56)),
    (-3.45508, 0.114, None),
    (20.363621, 0.88, (1.669, 19.5)),
    (15.796547, 0.9, None),  # 20
    (7.705553, 0.793, (1.544, 56)),
    (2.640792, 0.8, None),
    (0.0, 0.42, (1.544, 56)),
    (0.0, 0.6085, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (-0.6314559, -2.741777e-03, 6.99522e-04, -3.411525e-04, 4.995106e-05, -4.772775e-06, 2.125485e-07, 0.0, 0.0, 0.0, 0.0),
    2: (-0.6271914, -1.008686e-02, 4.555621e-03, -1.36389e-03, 2.90949e-04, -3.573189e-05, 1.699479e-06, 0.0, 0.0, 0.0, 0.0),
    3: (2.084682, -9.119547e-03, 4.189294e-03, -1.174728e-03, 2.595855e-04, -3.252407e-05, 1.432005e-06, 0.0, 0.0, 0.0, 0.0),
    4: (54.93979, -4.67287e-03, 3.016947e-04, -3.223151e-04, 6.621464e-05, -4.907226e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (90.0, -8.845852e-03, 1.71017e-03, -2.108555e-04, 5.825233e-05, -3.909367e-06, -4.433636e-08, 0.0, 0.0, 0.0, 0.0),
    7: (-29.76859, -8.438358e-03, 1.407088e-03, 1.227606e-04, -2.250843e-05, 5.63957e-06, -1.682513e-07, 0.0, 0.0, 0.0, 0.0),
    8: (-15.88839, -1.15872e-03, -1.393023e-03, -1.258772e-07, 7.457765e-08, 3.927212e-06, -1.404032e-07, 0.0, 0.0, 0.0, 0.0),
    9: (33.83414, -4.087094e-03, -1.456882e-03, 1.355436e-04, -8.075493e-05, 2.086967e-05, -1.589591e-06, 0.0, 0.0, 0.0, 0.0),
    11: (-0.2902372, -3.106785e-06, -7.633077e-05, 1.658392e-06, 3.649048e-06, 1.809059e-16, 3.164451e-08, 0.0, 0.0, 0.0, 0.0),
    12: (1.132726, -2.711913e-04, 4.441682e-05, -2.458957e-06, -2.825677e-06, -2.30727e-16, -3.992677e-08, 0.0, 0.0, 0.0, 0.0),
    13: (-90.0, -1.768873e-02, -3.30004e-03, 2.664723e-03, -1.18843e-03, 2.912892e-04, -3.595735e-05, 1.751509e-06, 0.0, 0.0, 0.0),
    14: (0.224746, -2.676548e-04, -3.099053e-06, 9.201344e-07, 1.523524e-07, -4.339363e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.01775548, 4.708714e-05, -1.570132e-05, -3.120251e-06, -4.416529e-07, -9.456102e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (41.59403, -2.225701e-02, -3.568965e-03, 4.472182e-03, -1.793133e-03, 3.514906e-04, -3.417306e-05, 1.319986e-06, 0.0, 0.0, 0.0),
    17: (9.136284, -1.524652e-02, 6.389601e-03, 1.079874e-03, -1.055883e-03, 2.401145e-04, -2.460835e-05, 9.809203e-07, 0.0, 0.0, 0.0),
    18: (-1.037686, 1.434782e-02, -3.84369e-03, 8.545744e-04, -3.906695e-05, -1.943747e-05, 2.964716e-06, -1.212972e-07, 0.0, 0.0, 0.0),
    19: (12.29703, 2.352303e-02, -1.259247e-02, 3.229943e-03, -6.217201e-04, 8.479526e-05, -7.63213e-06, 3.920922e-07, -8.484735e-09, 0.0, 0.0),
    20: (-7.64284, 6.666439e-03, -2.779619e-03, 1.900991e-04, 2.562712e-05, -7.098738e-06, 7.354156e-07, -4.142181e-08, 1.254133e-09, -1.598061e-11, 0.0),
    21: (-4.559653, -4.645464e-02, 7.403054e-03, -1.090436e-03, 1.276717e-04, -8.711592e-06, 2.40203e-07, 6.241164e-09, -6.527857e-10, 1.782577e-11, -1.726728e-13),
    22: (-5.632337, -2.353274e-02, 4.130416e-03, -6.014629e-04, 6.513436e-05, -4.969515e-06, 2.617017e-07, -9.310803e-09, 2.140859e-10, -2.883344e-12, 1.737479e-14),
}  # fmt: skip

ELEMENTS = {
    1: 1,
    2: 3,
    3: 6,
    4: 8,
    5: 11,
    6: 13,
    7: 15,
    8: 17,
    9: 19,
    10: 21,
}  # number: front surface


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
