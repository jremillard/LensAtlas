"""US11314061B2/embodiment-3: miniature camera lens, 7 elements, 6.636 mm, f/1.79. RayOptics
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
EPD = 6.636 / 1.79
HALF_FIELD = 41.375

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.725, None),  # 1: stop
    (2.654, 0.904, (1.545, 55.81)),
    (8.475, 0.056, None),
    (4.333, 0.273, (1.67, 19.39)),
    (3.166, 0.55, None),  # 5
    (13.271, 0.24, (1.67, 19.39)),
    (11.243, 0.422, None),
    (49.854, 0.725, (1.545, 55.81)),
    (-16.96, 0.692, None),
    (4.23, 0.4, (1.5661, 37.71)),  # 10
    (2.694, 0.257, None),
    (3.736, 0.663, (1.545, 55.81)),
    (-11.799, 0.928, None),
    (-7.889, 0.659, (1.5346, 55.69)),
    (3.645, 0.305, None),  # 15
    (0.0, 0.21, (1.5163, 64.14)),
    (0.0, 0.586, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.035035, 9.8814e-04, 5.1649e-04, -2.0455e-03, 3.1192e-03, -2.5259e-03, 1.2073e-03, -3.4213e-04, 5.3045e-05, -3.4801e-06),
    3: (-1.8781, -4.5439e-02, 5.3745e-02, -4.2417e-02, 2.383e-02, -9.7532e-03, 2.8821e-03, -5.9051e-04, 7.5614e-05, -4.5596e-06),
    4: (-2.0752, -4.9466e-02, 5.5107e-02, -3.5762e-02, 1.5375e-02, -4.2579e-03, 7.0936e-04, -5.4059e-05, 0.0, 0.0),
    5: (-0.76423, -7.7195e-03, 2.7709e-03, 2.659e-02, -4.3435e-02, 3.7168e-02, -1.9114e-02, 5.9201e-03, -1.0072e-03, 7.1942e-05),
    6: (5.8167, -2.2609e-02, -8.3089e-04, 8.6713e-03, -1.2831e-02, 1.014e-02, -4.5664e-03, 1.1252e-03, -1.1481e-04, 0.0),
    7: (-3.3811, -2.378e-02, 2.5427e-03, 1.9815e-03, -5.2731e-03, 5.0714e-03, -2.5143e-03, 6.6311e-04, -7.0667e-05, 0.0),
    8: (-10.0, -1.0727e-02, -9.4433e-03, 1.3177e-02, -1.3204e-02, 7.5347e-03, -2.5169e-03, 4.5546e-04, -3.3685e-05, 0.0),
    9: (10.0, -2.0232e-02, 4.3414e-03, -3.207e-03, 5.6132e-04, 2.8364e-04, -2.4671e-04, 7.9543e-05, -1.2522e-05, 7.9631e-07),
    10: (-9.7371, -6.0561e-02, 2.7011e-02, -7.5511e-03, 4.4619e-04, 4.4955e-04, -1.7968e-04, 3.2164e-05, -2.8921e-06, 1.0495e-07),
    11: (-1.0664, -9.5701e-02, 2.7623e-02, -8.0719e-03, 2.1928e-03, -4.7766e-04, 7.4402e-05, -7.4339e-06, 4.1646e-07, -9.8443e-09),
    12: (-0.45947, 2.212e-03, -1.0127e-02, 3.383e-03, -8.5977e-04, 7.8958e-05, 1.155e-05, -3.3448e-06, 2.8431e-07, -8.4484e-09),
    13: (0.0, 3.5396e-02, -3.2726e-03, -1.5781e-03, 3.4346e-04, -1.4938e-05, -2.7141e-06, 3.9774e-07, -2.0364e-08, 3.8059e-10),
    14: (0.0, -4.8902e-02, 8.0063e-03, -2.1481e-04, -6.2412e-05, 8.4415e-06, -5.1915e-07, 1.7937e-08, -3.377e-10, 2.7096e-12),
    15: (-0.53185, -5.525e-02, 1.1539e-02, -1.9022e-03, 2.1877e-04, -1.6752e-05, 8.2632e-07, -2.5111e-08, 4.2768e-10, -3.1343e-12),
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
