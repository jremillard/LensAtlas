"""US10330895B2/embodiment-2: miniature camera lens, 7 elements, 3.685 mm, f/1.81. RayOptics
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
EPD = 3.685 / 1.81
HALF_FIELD = 37.97

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3, None),  # 1: stop
    (1.787, 0.499, (1.544, 56.1)),
    (4.52, 0.03, None),
    (1.639, 0.272, (1.66, 20.41)),
    (1.372, 0.443, None),  # 5
    (18.218, 0.563, (1.544, 56.1)),
    (-8.447, 0.082, None),
    (7.53, 0.23, (1.91, 23)),
    (4.703, 0.076, None),
    (19.89, 0.2, (1.85, 21.4)),  # 10
    (-601.005, 0.242, None),
    (2.805, 0.427, (1.544, 56.1)),
    (-8.961, 0.557, None),
    (-5.80972, 0.26, (1.535, 56.1)),
    (1.817819, 0.175, None),  # 15
    (0.0, 0.21, (1.516, 64.16)),
    (0.0, 0.393, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.81608, 2.1737e-02, -2.184e-02, 3.742e-02, -4.1953e-02, 1.3434e-02, 1.1882e-02, -9.8503e-03),
    3: (-8.2914, -6.2634e-01, 2.2574e+00, -5.137e+00, 7.505e+00, -6.7691e+00, 3.413e+00, -7.3708e-01),
    4: (-2.453, -6.143e-01, 1.9911e+00, -4.2986e+00, 6.2146e+00, -5.6373e+00, 2.8826e+00, -6.3495e-01),
    5: (-0.10787, -1.795e-01, 2.4516e-01, -3.6519e-01, 6.5972e-01, -8.8129e-01, 6.5573e-01, -2.0084e-01),
    6: (39.197, -5.5312e-02, 1.4402e-01, -8.8512e-01, 2.1415e+00, -2.9546e+00, 2.126e+00, -6.3329e-01),
    7: (53.364, -3.0377e-01, 7.3757e-01, -1.6098e+00, 2.0332e+00, -1.5779e+00, 7.0985e-01, -1.4494e-01),
    8: (15.458, -4.2167e-01, 8.2304e-01, -1.1946e+00, 1.0886e+00, -5.7553e-01, 1.6615e-01, -2.0584e-02),
    9: (-53.588, -2.2286e-01, 3.9554e-01, -7.6202e-01, 8.8825e-01, -5.8369e-01, 2.0389e-01, -2.9069e-02),
    10: (32.997, 4.7196e-02, 2.2134e-02, -3.8098e-01, 5.6059e-01, -3.7875e-01, 1.2456e-01, -1.5902e-02),
    12: (-0.47933, -2.0231e-03, -2.077e-01, 1.5623e-01, -1.3353e-02, -3.5368e-02, 1.531e-02, -1.9555e-03),
    13: (10.659, 2.0528e-01, -3.3494e-01, 1.8659e-01, -1.8783e-02, -2.3086e-02, 9.0763e-03, -1.0065e-03),
    14: (5.4508, -2.0301e-01, -2.0478e-02, 6.518e-02, -2.1155e-02, 2.6141e-03, -9.4894e-05, -2.4885e-06),
    15: (-6.4639, -1.863e-01, 8.6098e-02, -2.6116e-02, 5.1353e-03, -6.2899e-04, 4.0585e-05, -1.0307e-06),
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
