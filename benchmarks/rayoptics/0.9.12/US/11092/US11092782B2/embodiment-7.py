"""US11092782B2/embodiment-7: wide-angle lens, 7 elements, 2.9 mm. RayOptics 0.9.12.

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
EPD = 2.9 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 46.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.0827, None),  # 1: stop
    (1.9267, 0.5136, (1.546, 56.11)),
    (3.5669, 0.1, None),
    (3.4108, 0.2479, (1.656, 21.52)),
    (4.208, 0.1001, None),  # 5
    (3.0557, 0.2114, (1.656, 21.52)),
    (3.1745, 0.1015, None),
    (3.0271, 0.2105, (1.656, 21.52)),
    (2.4043, 0.1001, None),
    (50.0, 0.8785, (1.546, 56.11)),  # 10
    (-1.1138, 0.1001, None),
    (3.8022, 0.2811, (1.656, 21.52)),
    (2.5367, 0.1323, None),
    (2.9311, 0.296, (1.546, 56.11)),
    (0.9125, 0.5956, None),  # 15
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.1925, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.3029, -3.7785e-02, 6.7372e-01, -8.3423e+00, 4.436e+01, -1.2234e+02, 1.6967e+02, -9.4047e+01, 0.0, 0.0),
    3: (-70.0647, -1.2369e-01, 7.0766e-01, -5.8219e+00, 1.818e+01, -3.1224e+01, 2.7822e+01, -9.8383e+00, 0.0, 0.0),
    4: (-13.9951, -7.1397e-02, 5.7666e-02, -1.5389e+00, 4.533e+00, -8.4918e+00, 8.7874e+00, -3.5398e+00, 0.0, 0.0),
    5: (-50.7473, 3.6925e-02, -1.4167e-01, -1.1943e-01, 3.2391e-01, -7.0879e-01, 7.7306e-01, -2.831e-01, 0.0, 0.0),
    6: (-16.3219, -1.9623e-01, 8.2107e-01, -4.0205e+00, 1.0265e+01, -1.5598e+01, 1.2697e+01, -4.1308e+00, 0.0, 0.0),
    7: (-24.3645, -7.6867e-02, 3.9099e-01, -1.6412e+00, 3.1161e+00, -3.3134e+00, 1.8743e+00, -4.1527e-01, 0.0, 0.0),
    8: (-93.5876, 1.0329e-01, -1.1287e+00, 3.3157e+00, -6.1607e+00, 7.1031e+00, -4.4997e+00, 1.1782e+00, 0.0, 0.0),
    9: (-22.6762, 4.8885e-02, -4.7698e-01, 9.9194e-01, -1.3722e+00, 1.2454e+00, -6.3512e-01, 1.3501e-01, 0.0, 0.0),
    10: (66.4306, 3.5902e-02, 1.3595e-01, -4.5997e-01, 6.3089e-01, -4.3176e-01, 1.4837e-01, -2.1391e-02, 0.0, 0.0),
    11: (-3.0019, -2.8794e-02, -2.3891e-01, 6.3925e-01, -8.6311e-01, 6.761e-01, -2.6796e-01, 4.1145e-02, 0.0, 0.0),
    12: (-101.0183, 2.3106e-01, -8.106e-01, 9.5742e-01, -5.6199e-01, -4.1272e-02, 2.9329e-01, -1.8837e-01, 5.2136e-02, -5.4856e-03),
    13: (-39.4121, 4.5022e-01, -1.1619e+00, 1.4424e+00, -1.1987e+00, 6.7111e-01, -2.4383e-01, 5.4443e-02, -6.7442e-03, 3.5343e-04),
    14: (0.588, -2.4042e-01, 1.3226e-01, -1.5431e-01, 1.5044e-01, -8.154e-02, 2.5299e-02, -4.5379e-03, 4.4005e-04, -1.7932e-05),
    15: (-4.969, -2.1424e-01, 1.6768e-01, -8.835e-02, 3.4855e-02, -1.0679e-02, 2.3576e-03, -3.3534e-04, 2.6765e-05, -8.9918e-07),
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
