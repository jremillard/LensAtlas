"""US11314061B2/embodiment-1: miniature camera lens, 7 elements, 6.783 mm, f/1.79. RayOptics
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
EPD = 6.783 / 1.79
HALF_FIELD = 40.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.787, None),  # 1: stop
    (2.534, 1.011, (1.545, 55.81)),
    (19.662, 0.04, None),
    (6.193, 0.24, (1.67, 19.39)),
    (3.278, 0.586, None),  # 5
    (-37.573, 0.29, (1.67, 19.39)),
    (78.277, 0.176, None),
    (10.503, 0.707, (1.545, 55.81)),
    (-72.596, 0.695, None),
    (9.453, 0.4, (1.5661, 37.71)),  # 10
    (5.537, 0.393, None),
    (2.759, 0.816, (1.545, 55.81)),
    (4.01, 0.759, None),
    (-110.751, 0.767, (1.5346, 55.69)),
    (4.711, 0.305, None),  # 15
    (0.0, 0.21, (1.5163, 64.14)),
    (0.0, 0.501, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, 1.3823e-03, -5.7227e-04, 1.4934e-03, -2.1377e-03, 1.9516e-03, -1.0665e-03, 3.4224e-04, -5.9536e-05, 4.3663e-06),
    3: (0.0, 5.16e-02, -1.0927e-01, 1.4313e-01, -1.2189e-01, 6.8841e-02, -2.5492e-02, 5.9374e-03, -7.8729e-04, 4.5284e-05),
    4: (0.0, 4.9555e-02, -1.1225e-01, 1.449e-01, -1.2116e-01, 6.7951e-02, -2.5313e-02, 6.0192e-03, -8.255e-04, 4.9265e-05),
    5: (0.0, 1.5681e-02, -2.1253e-02, 1.0954e-02, 1.6082e-02, -2.8781e-02, 2.0771e-02, -8.1247e-03, 1.7147e-03, -1.5404e-04),
    6: (0.0, -1.2393e-02, 4.3969e-03, -2.8523e-02, 6.3262e-02, -7.4519e-02, 5.0812e-02, -2.0125e-02, 4.3343e-03, -3.9262e-04),
    7: (0.0, -3.3233e-02, 2.4851e-02, -4.6323e-02, 6.0242e-02, -5.0495e-02, 2.698e-02, -8.8346e-03, 1.6393e-03, -1.3265e-04),
    8: (0.0, -3.1793e-02, 1.0297e-02, -1.3437e-02, 1.0962e-02, -5.7725e-03, 1.866e-03, -3.3336e-04, 2.9787e-05, -1.0739e-06),
    9: (0.0, -1.0105e-02, -1.6025e-02, 2.0127e-02, -1.7856e-02, 9.9384e-03, -3.4987e-03, 7.5466e-04, -9.0841e-05, 4.6646e-06),
    10: (0.0, -2.7561e-02, 6.0262e-03, 3.2202e-03, -5.0131e-03, 2.3283e-03, -5.7066e-04, 7.9112e-05, -5.9158e-06, 1.8918e-07),
    11: (0.0, -7.7871e-02, 3.8259e-02, -1.2705e-02, 1.8095e-03, 1.2209e-04, -8.0793e-05, 1.1616e-05, -7.4836e-07, 1.8689e-08),
    12: (-1.0, -7.3692e-02, 2.1552e-02, -6.68e-03, 1.7851e-03, -4.7927e-04, 9.9738e-05, -1.2469e-05, 8.1448e-07, -2.1417e-08),
    13: (0.0, -3.8305e-02, 4.9978e-03, -1.7559e-04, -2.0107e-04, 5.0159e-05, -5.3946e-06, 2.9872e-07, -8.1713e-09, 8.3688e-11),
    14: (0.0, -5.4779e-02, 9.3036e-03, -6.5955e-04, 1.1792e-05, 1.5553e-06, -1.3305e-07, 4.8218e-09, -8.8191e-11, 6.672e-13),
    15: (-0.2012, -4.6149e-02, 9.7342e-03, -1.8309e-03, 2.4751e-04, -2.1702e-05, 1.1863e-06, -3.8886e-08, 6.9903e-10, -5.3047e-12),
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
