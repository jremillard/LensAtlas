"""US12072474B2/example-1: wide-angle lens, 7 elements, 2.08 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.08 / 2.2
HALF_FIELD = 67.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (22.1136, 0.2426, (1.55, 56.1)),  # 1
    (2.3258, 1.4507, None),
    (2.6777, 0.6692, (1.67, 19)),
    (2.984, 0.3503, None),
    (0.0, -0.0065, None),  # 5: stop
    (6.9846, 1.1249, (1.55, 56.1)),
    (-1.8465, 0.3757, None),
    (5.0488, 0.2426, (1.68, 19.2)),
    (2.8171, 0.4768, None),
    (-1.2388, 0.7628, (1.55, 56.1)),  # 10
    (-1.2399, 0.0347, None),
    (2.7154, 1.7405, (1.54, 56)),
    (-2.2547, 0.1124, None),
    (-5.6843, 0.2426, (1.67, 19)),
    (2.6441, 0.0347, None),  # 15
    (0.0, 0.2426, (1.52, 64.2)),
    (0.0, 0.6815, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    1: (0.0, -1.3569e-02, 4.149e-03, -5.8071e-04, 4.7214e-05, -2.132e-06, 3.9888e-08, 1.1027e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -3.6714e-02, -1.8027e-03, 9.3691e-03, -9.8414e-03, 6.8829e-03, -3.1385e-03, 9.1122e-04, -1.63e-04, 1.6376e-05, -7.0848e-07, 0.0, 0.0, 0.0),
    3: (0.0, 2.3791e-02, -3.8989e-04, 3.7173e-02, -5.9683e-02, 5.026e-02, -2.1685e-02, 1.7794e-03, 8.2019e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.0881e-01, 8.9334e-02, -2.3055e-01, 9.5076e-01, -1.891e+00, 1.8665e+00, -7.1042e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 2.2692e-02, 1.4194e-03, 1.2527e-01, -1.4644e+00, 6.1851e+00, -1.2172e+01, 9.1054e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -9.0684e-02, 1.2952e-01, -2.0387e-01, 2.1871e-01, -1.6764e-01, 5.7253e-02, 3.1349e-03, -5.7468e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -3.5882e-01, 2.3513e-01, -2.2333e-01, 3.4342e-01, -3.043e-01, 1.256e-01, -1.8985e-02, -6.0068e-04, -1.0538e-04, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -2.6744e-01, 2.0447e-01, -1.5135e-01, 1.0902e-01, -4.8561e-02, 1.081e-02, -9.1057e-04, -1.943e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 2.2325e-01, -7.4938e-02, 2.6321e-02, -6.5435e-02, 5.7591e-02, -1.904e-02, 2.1462e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.0, 2.8912e-02, 1.0519e-02, 6.0638e-04, -3.9976e-03, -8.5993e-04, 1.6059e-03, -9.7711e-04, 6.6904e-04, -3.5655e-04, 1.2815e-04, -3.028e-05, 4.2285e-06, -2.7002e-07),
    12: (-1.0, -5.0849e-02, 1.6544e-02, -4.5954e-03, 7.7223e-04, -7.1454e-05, 3.3343e-06, -5.5387e-08, -3.8811e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-1.0, 4.8791e-02, -1.3772e-02, 4.144e-03, -7.922e-04, 8.0384e-05, -3.9366e-06, 6.8386e-08, -1.0818e-10, 2.8748e-11, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -1.0614e-02, -3.3922e-03, 3.232e-03, -7.4193e-04, 7.6228e-05, -3.5235e-06, 4.5072e-08, 9.2872e-10, -1.9506e-11, 9.5842e-13, 0.0, 0.0, 0.0),
    15: (-1.0, -9.8027e-02, 2.6898e-02, -4.3742e-03, 4.3404e-04, -2.6082e-05, 8.7751e-07, -1.2693e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
