"""US11774722B2/embodiment-2: miniature camera lens, 9 elements, 6.071 mm, f/1.95. RayOptics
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
EPD = 6.071 / 1.95
HALF_FIELD = 44.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.31, None),  # 1: stop
    (4.362, 0.3, (1.5444, 55.82)),
    (5.593, 0.217, None),
    (6.289, 0.263, (1.5444, 55.82)),
    (5.337, 0.025, None),  # 5
    (3.503, 0.311, (1.6613, 20.37)),
    (4.721, 0.569, None),
    (19.328, 0.673, (1.5444, 55.82)),
    (-4.34, 0.068, None),
    (-2.746, 0.494, (1.6613, 20.37)),  # 10
    (-6.076, 0.035, None),
    (-9.097, 1.33, (1.5444, 55.82)),
    (-5.442, 0.04, None),
    (2.931, 0.563, (1.5346, 55.69)),
    (4.056, 1.48, None),  # 15
    (3.633, 0.368, (1.6613, 20.37)),
    (3.18, 1.07, None),
    (5.26, 0.586, (1.6359, 23.82)),
    (2.628, 0.411, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.187, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.5531, 6.0351e-04, -4.6748e-03, 1.2693e-02, -1.6687e-02, 1.4022e-02, -7.6128e-03, 2.6206e-03, -5.1848e-04, 4.5071e-05),
    3: (2.0931, -7.5997e-03, -1.0908e-03, 5.6149e-03, -6.4955e-03, 2.8575e-03, 1.8198e-04, -6.0856e-04, 2.098e-04, -2.4596e-05),
    4: (-15.492, -1.4894e-02, -3.4081e-03, 6.9388e-03, -1.1998e-02, 4.6202e-03, 2.1851e-03, -2.2996e-03, 6.9411e-04, -7.4734e-05),
    5: (-100.89, -9.2365e-02, 1.6655e-01, -1.691e-01, 7.76e-02, -2.7065e-03, -1.4425e-02, 7.0743e-03, -1.4768e-03, 1.2132e-04),
    6: (-15.645, -9.2139e-02, 2.036e-01, -2.2465e-01, 1.5171e-01, -6.575e-02, 1.8335e-02, -3.1885e-03, 3.1596e-04, -1.3706e-05),
    7: (-10.309, -1.7638e-03, -3.6412e-04, 1.9835e-02, -2.9932e-02, 2.1527e-02, -8.9648e-03, 2.2051e-03, -2.9834e-04, 1.7198e-05),
    8: (-340.04, -1.2394e-02, -5.2191e-03, 4.006e-03, -5.7269e-03, 4.6409e-03, -2.5426e-03, 8.6508e-04, -1.5587e-04, 1.1344e-05),
    9: (3.0476, 1.3977e-02, -4.3396e-02, 2.5402e-02, -2.8788e-03, -3.914e-03, 2.3622e-03, -6.1961e-04, 8.2131e-05, -4.4082e-06),
    10: (-10.996, -1.4145e-02, -2.6753e-02, 2.2272e-02, -4.4412e-03, -2.7097e-03, 2.0881e-03, -6.2159e-04, 9.0033e-05, -5.1667e-06),
    11: (-63.25, -2.9034e-02, 6.5601e-03, 1.0628e-03, -7.885e-04, 2.2633e-04, -5.2916e-05, 8.8083e-06, -8.0499e-07, 2.9693e-08),
    12: (2.7119, -2.8617e-02, 9.3714e-03, -3.7506e-03, 2.6894e-03, -1.0405e-03, 2.1493e-04, -2.4792e-05, 1.5157e-06, -3.8339e-08),
    13: (2.3768, -2.5008e-02, 8.8336e-03, -2.3474e-03, 4.9938e-04, -8.2547e-05, 9.3044e-06, -6.2973e-07, 2.2545e-08, -3.2393e-10),
    14: (-1.2115, 5.3223e-03, -5.4583e-03, 1.6288e-03, -3.2623e-04, 4.0339e-05, -3.2213e-06, 1.7058e-07, -6.0881e-09, 1.2019e-10),
    15: (-4.3943, 4.2573e-02, -1.8751e-02, 5.3208e-03, -1.0507e-03, 1.3877e-04, -1.2033e-05, 6.6056e-07, -2.0888e-08, 2.9006e-10),
    16: (-3.8875, -1.9092e-02, 6.1789e-03, -2.002e-03, 3.5096e-04, -3.6396e-05, 2.2521e-06, -7.507e-08, 9.3265e-10, 4.6457e-12),
    17: (-8.081, -1.1153e-02, 4.2363e-03, -1.7818e-03, 3.7835e-04, -5.023e-05, 4.27e-06, -2.197e-07, 6.1594e-09, -7.1977e-11),
    18: (-41.384, -3.3688e-02, -1.3513e-03, 2.2603e-03, -5.628e-04, 7.2458e-05, -5.3958e-06, 2.348e-07, -5.5767e-09, 5.6175e-11),
    19: (-6.449, -2.182e-02, 3.1335e-03, -2.6359e-04, 1.2226e-05, -1.5922e-07, -1.395e-08, 8.0064e-10, -1.6872e-11, 1.295e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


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
