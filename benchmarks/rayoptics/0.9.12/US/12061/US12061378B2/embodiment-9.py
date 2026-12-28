"""US12061378B2/embodiment-9: miniature camera lens, 9 elements, 7.6 mm, f/1.94. RayOptics 0.9.12.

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
EPD = 7.6 / 1.94
HALF_FIELD = 42.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.815, None),  # 1: stop
    (2.794, 1.008, (1.545, 56.1)),
    (16.439, 0.035, None),
    (11.763, 0.315, (1.62, 23.4)),
    (5.092, 0.554, None),  # 5
    (21.653, 0.335, (1.686, 18.4)),
    (13.617, 0.062, None),
    (0.0, 0.006, None),
    (27.178, 0.494, (1.544, 56)),
    (122.43, 0.191, None),  # 10
    (50.72, 0.448, (1.544, 56)),
    (-16.389, 0.21, None),
    (-14.141, 0.431, (1.577, 33.5)),
    (-145.706, 0.543, None),
    (8.904, 0.493, (1.566, 37.4)),  # 15
    (6.994, 0.229, None),
    (3.228, 0.689, (1.544, 56)),
    (6.9, 1.032, None),
    (-8.117, 0.714, (1.534, 55.9)),
    (5.762, -1.5, None),  # 20
    (0.0, 2.0, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.386, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.3697, 3.0893e-03, 9.211e-04, -6.748e-04, 5.7422e-04, -2.4091e-04, 5.2347e-05, -4.7657e-06, 0.0, 0.0),
    3: (-29.196, -1.6802e-02, 2.2336e-02, -1.3582e-02, 5.0782e-03, -1.1526e-03, 1.478e-04, -8.5064e-06, 0.0, 0.0),
    4: (9.9899, -2.2355e-02, 2.5457e-02, -1.4137e-02, 4.8111e-03, -8.7594e-04, 6.9555e-05, 0.0, 0.0, 0.0),
    5: (5.0171, -1.1638e-02, 1.0342e-02, -7.4706e-03, 3.6387e-03, -9.2912e-04, 1.0208e-04, 0.0, 0.0, 0.0),
    6: (-65.623, -1.8988e-02, 2.4998e-03, -3.1646e-03, 2.3837e-03, -6.7564e-04, 6.0788e-05, 0.0, 0.0, 0.0),
    7: (12.687, -1.3815e-02, 1.4739e-03, -6.9329e-03, 5.4222e-03, -1.4671e-03, 1.4052e-04, 0.0, 0.0, 0.0),
    9: (50.0, -2.6813e-03, 1.0185e-02, -2.1215e-02, 1.486e-02, -5.2763e-03, 9.8054e-04, -7.4418e-05, 0.0, 0.0),
    10: (-17.175, -6.9926e-03, -1.6928e-03, -2.1374e-03, 2.0345e-03, -9.4161e-04, 2.2449e-04, -1.9426e-05, 0.0, 0.0),
    11: (50.0, -3.9571e-03, -4.1299e-03, -1.1881e-02, 1.3896e-02, -7.6145e-03, 2.4692e-03, -4.6873e-04, 4.7735e-05, -2.0141e-06),
    12: (26.791, 2.4704e-02, -2.4193e-02, 7.7232e-03, -1.3785e-03, 2.3939e-04, -3.9215e-05, 3.6436e-06, -1.2934e-07, 0.0),
    13: (13.941, 1.6653e-02, -2.2086e-02, 1.0243e-02, -2.967e-03, 5.9148e-04, -7.59e-05, 5.427e-06, -1.6074e-07, 0.0),
    14: (-26.77, -2.2475e-03, -1.5712e-02, 9.0839e-03, -2.8352e-03, 5.4239e-04, -6.2794e-05, 4.2413e-06, -1.5288e-07, 2.2564e-09),
    15: (0.0000000000000000003632, 1.4008e-02, -1.4826e-02, 5.1384e-03, -1.2404e-03, 2.094e-04, -2.5704e-05, 2.1504e-06, -1.0349e-07, 2.0874e-09),
    16: (-12.994, -1.9542e-03, -6.1642e-03, 2.0315e-03, -3.5358e-04, 3.2318e-05, -1.1526e-06, -3.0099e-08, 3.4557e-09, -7.2187e-11),
    17: (-1.2817, -2.2436e-02, -4.2652e-04, -9.2564e-04, 4.4717e-04, -8.046e-05, 7.5847e-06, -3.9754e-07, 1.0987e-08, -1.2519e-10),
    18: (-12.488, 9.7567e-03, -8.0607e-03, 1.3779e-03, -8.5915e-05, -3.0586e-06, 7.8751e-07, -4.8424e-08, 1.3507e-09, -1.4752e-11),
    19: (-0.057634, -2.8307e-02, 4.5049e-03, -3.0999e-04, 6.559e-06, 5.8618e-07, -5.2241e-08, 1.822e-09, -3.084e-11, 2.0816e-13),
    20: (-1.0087, -3.2141e-02, 4.9224e-03, -5.0203e-04, 3.1555e-05, -1.1137e-06, 1.4646e-08, 3.0818e-10, -1.2673e-11, 1.1931e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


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
