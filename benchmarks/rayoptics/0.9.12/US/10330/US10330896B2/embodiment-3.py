"""US10330896B2/embodiment-3: miniature camera lens, 7 elements, 4.108 mm, f/1.78. RayOptics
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
EPD = 4.108 / 1.78
HALF_FIELD = 39.875

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.232, None),  # 1: stop
    (2.137, 0.65, (1.5462, 55.95)),
    (18.865, 0.039, None),
    (5.442, 0.248, (1.658, 21.49)),
    (3.312, 0.536, None),  # 5
    (-6.212, 0.359, (1.658, 21.49)),
    (-6.99, 0.073, None),
    (18.417, 0.495, (1.5462, 55.95)),
    (14.115, 0.329, None),
    (25.71, 0.828, (1.5462, 55.95)),  # 10
    (-1.283, 0.073, None),
    (-34.733, 0.529, (1.9809, 21.5)),
    (-49.621, 0.288, None),
    (-5.06, 0.252, (1.9185, 39.33)),
    (2.42, 0.5, None),  # 15
    (0.0, 0.21, (1.5187, 64.17)),
    (0.0, 0.305, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.23988, 9.3128e-03, -1.6168e-03, -2.0844e-05, 4.6931e-04, 6.5313e-05, -4.9475e-04, -2.7008e-04),
    3: (-98.918, -2.9477e-02, 8.4744e-03, -1.3128e-03, 2.8281e-04, -6.6463e-04, -1.6211e-03, 3.3495e-04),
    4: (-39.389, -3.9652e-02, -4.3983e-03, 1.3443e-02, -2.7626e-03, -2.3218e-04, 6.907e-04, -1.0637e-03),
    5: (-11.599, -1.3945e-02, -1.1663e-02, -2.9909e-04, -4.1287e-03, 9.9685e-04, 3.0646e-03, -3.2158e-03),
    6: (19.676, -4.9976e-02, -3.0746e-02, -3.7877e-02, 6.0405e-03, 7.6657e-03, -1.1833e-02, 8.3377e-03),
    7: (27.849, -1.2528e-02, -3.8244e-02, 8.996e-03, 6.7476e-03, -2.2807e-03, -1.9567e-03, 2.0608e-03),
    8: (81.727, -5.0064e-02, 1.3214e-02, 9.2451e-04, -2.6624e-04, -1.4641e-04, -1.3196e-04, 1.1051e-04),
    9: (-99.013, -7.4498e-02, 1.5592e-03, 2.7059e-03, -1.6905e-04, -3.5079e-04, -3.6423e-05, 1.1382e-04),
    10: (66.217, -4.102e-02, 1.1655e-03, -1.9487e-05, -1.1606e-03, 1.3354e-04, 8.8346e-05, -8.223e-06),
    11: (-3.531, -3.5897e-02, 1.7734e-02, -1.0928e-03, -4.5714e-04, -3.2803e-05, 1.0741e-05, -2.6329e-07),
    12: (55.594, -1.5724e-02, -3.6779e-04, 3.4541e-04, 6.6085e-06, -3.2998e-05, 1.2035e-07, 9.0091e-07),
    13: (-74.444, -8.5032e-03, 1.3527e-04, 6.9666e-05, 6.643e-06, -8.8761e-07, -1.2e-07, 2.4997e-08),
    14: (1.1839, -3.8783e-03, 2.3317e-03, 4.3978e-05, -1.3667e-05, -1.1329e-06, -2.2779e-08, 1.0462e-08),
    15: (-18.055, -2.4347e-02, 4.3695e-03, -5.1301e-04, 1.9922e-05, 1.0842e-06, 1.2837e-08, -1.1436e-08),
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
