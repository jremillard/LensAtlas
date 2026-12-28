"""US11092782B2/embodiment-3: wide-angle lens, 7 elements, 3.01 mm. RayOptics 0.9.12.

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
EPD = 3.01 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 46.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1205, None),  # 1: stop
    (1.8985, 0.549, (1.546, 56.11)),
    (6.5658, 0.1, None),
    (6.688, 0.24, (1.656, 21.52)),
    (4.0631, 0.1, None),  # 5
    (2.9418, 0.2164, (1.656, 21.52)),
    (3.6143, 0.0987, None),
    (2.5604, 0.2168, (1.656, 21.52)),
    (2.5444, 0.1085, None),
    (-4.7213, 0.8523, (1.546, 56.11)),  # 10
    (-0.9987, 0.1, None),
    (5.7881, 0.28, (1.656, 21.52)),
    (3.2167, 0.1445, None),
    (2.9515, 0.3066, (1.546, 56.11)),
    (0.9136, 0.5827, None),  # 15
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.1796, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0099, -3.57e-02, 1.5025e-01, -1.0918e+00, 3.8881e+00, -8.0402e+00, 8.7061e+00, -3.8822e+00, 0.0, 0.0),
    3: (6.157, -1.1696e-01, -8.4281e-02, 2.7029e-01, -1.0215e+00, 1.5464e+00, -1.3717e+00, 6.0451e-01, 0.0, 0.0),
    4: (23.1426, -1.3432e-01, -4.031e-02, 6.334e-01, -2.3595e+00, 3.6635e+00, -3.2249e+00, 1.2902e+00, 0.0, 0.0),
    5: (-67.8439, -8.2452e-04, -2.2971e-01, 6.3087e-01, -9.1763e-01, -3.0825e-02, 7.8152e-01, -3.5833e-01, 0.0, 0.0),
    6: (-5.6052, -5.8523e-02, 3.5996e-01, -3.0321e+00, 9.1176e+00, -1.5209e+01, 1.2933e+01, -4.2585e+00, 0.0, 0.0),
    7: (-10.0259, -5.0598e-02, 3.8505e-01, -1.6528e+00, 3.2031e+00, -3.724e+00, 2.4415e+00, -6.5576e-01, 0.0, 0.0),
    8: (-67.053, 1.0055e-01, -1.3893e+00, 4.134e+00, -7.4468e+00, 8.168e+00, -4.8871e+00, 1.1971e+00, 0.0, 0.0),
    9: (-28.9821, 8.226e-02, -7.1408e-01, 1.5991e+00, -2.224e+00, 1.957e+00, -9.6866e-01, 2.0063e-01, 0.0, 0.0),
    10: (-82.7557, 5.485e-02, 8.4064e-02, -4.5142e-01, 8.2674e-01, -7.3254e-01, 3.2145e-01, -5.7205e-02, 0.0, 0.0),
    11: (-2.7766, -9.2939e-03, -3.1807e-01, 7.7505e-01, -1.0086e+00, 7.6487e-01, -2.9487e-01, 4.434e-02, 0.0, 0.0),
    12: (-98.878, 2.6645e-01, -9.9065e-01, 1.2848e+00, -8.3015e-01, 2.4722e-02, 3.4289e-01, -2.312e-01, 6.471e-02, -6.8507e-03),
    13: (-36.7045, 5.0169e-01, -1.4333e+00, 1.9561e+00, -1.7173e+00, 9.818e-01, -3.5796e-01, 7.9724e-02, -9.8477e-03, 5.1573e-04),
    14: (0.6148, -2.6736e-01, 1.3906e-01, -1.531e-01, 1.5462e-01, -8.6893e-02, 2.776e-02, -5.0991e-03, 5.0429e-04, -2.0889e-05),
    15: (-5.364, -2.2461e-01, 2.1048e-01, -1.5857e-01, 8.9882e-02, -3.4669e-02, 8.5315e-03, -1.2706e-03, 1.0398e-04, -3.5821e-06),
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
