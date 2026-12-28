"""US11550127B2/example-5: wide-angle lens, 8 elements, 4.87 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 4.87 / 2.2
HALF_FIELD = 50.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.2071, 0.2, (1.65, 33.5)),  # 1
    (2.867, 0.166, None),
    (7.0755, 0.15, (1.72, 36)),
    (3.5514, 0.0351, None),
    (2.2911, 0.7108, (1.74, 45.2)),  # 5
    (-5.1382, 0.03, None),
    (4.2, 0.2469, (1.62, 60.3)),
    (4.0, 0.0622, None),
    (0.0, 0.0539, None),  # 9: stop
    (5.0637, 0.2, (1.76, 27.6)),  # 10
    (2.9427, 0.3337, None),
    (-52.1796, 0.4692, (1.49, 70.4)),
    (-3.6191, 0.9854, None),
    (-8.2268, 0.6213, (1.76, 27.6)),
    (-5.2223, 1.0266, None),  # 15
    (-2.9767, 0.3456, (1.56, 45.5)),
    (7.4988, 0.345, None),
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.3082, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (2.5865, -7.6179e-02, 4.112e-03, 2.4188e-02, -1.7937e-02, 7.1756e-03, -1.8736e-03, 3.197e-04, -3.225e-05, 1.4511e-06),
    2: (-0.1139, -4.7284e-02, -1.9072e-02, 6.6885e-02, -7.8017e-02, 5.076e-02, -1.9916e-02, 4.7024e-03, -6.184e-04, 3.4834e-05),
    3: (-2.2234, -4.5156e-02, 5.2678e-02, 1.9801e-05, -5.5721e-02, 5.2017e-02, -2.2753e-02, 5.3871e-03, -6.4729e-04, 2.8655e-05),
    4: (0.8333, -2.1992e-01, 3.002e-01, -2.9451e-01, 2.0414e-01, -1.0158e-01, 3.5939e-02, -8.7236e-03, 1.3329e-03, -9.7565e-05),
    5: (-0.2405, -1.1831e-01, 2.0447e-01, -2.5452e-01, 2.3498e-01, -1.6053e-01, 7.9274e-02, -2.6792e-02, 5.386e-03, -4.6618e-04),
    6: (-4.44, 7.2722e-02, -9.3478e-02, 1.1635e-01, -1.2559e-01, 1.089e-01, -6.7582e-02, 2.6838e-02, -6.0566e-03, 6.0035e-04),
    7: (3.0129, -5.1673e-02, 2.4759e-02, -2.1719e-02, -3.5317e-02, 1.4342e-01, -2.0692e-01, 1.5405e-01, -5.8812e-02, 9.0566e-03),
    8: (-2.7102, -1.4123e-01, 1.6742e-01, -2.6786e-01, 3.1775e-01, -2.428e-01, 8.7491e-02, 1.3572e-02, -2.2946e-02, 5.5798e-03),
    10: (3.9057, -2.486e-02, -3.3779e-02, -2.7575e-03, 3.9203e-02, -5.0485e-02, 6.3168e-02, -6.7957e-02, 4.1701e-02, -1.0405e-02),
    11: (1.1254, 5.4825e-03, -5.8822e-02, 6.7581e-02, -1.0686e-01, 1.8262e-01, -2.073e-01, 1.414e-01, -5.3355e-02, 8.6611e-03),
    12: (55.0, -1.7683e-03, 4.6669e-03, -4.1443e-02, 1.02e-01, -1.7009e-01, 1.7872e-01, -1.1278e-01, 3.7982e-02, -4.9067e-03),
    13: (0.9079, -1.1633e-02, -2.9109e-02, 9.2421e-02, -2.1965e-01, 3.3338e-01, -3.2588e-01, 1.9726e-01, -6.737e-02, 9.9689e-03),
    14: (7.1373, -2.9519e-03, -1.1432e-02, 2.0215e-04, 1.2774e-03, -1.4683e-03, 7.7882e-04, -2.2023e-04, 2.5294e-05, 1.0223e-07),
    15: (-29.2728, -5.28e-03, 3.963e-03, -7.056e-03, 3.8514e-03, -1.22e-03, 2.4711e-04, -3.0581e-05, 2.0707e-06, -5.8261e-08),
    16: (-1.3011, 1.5719e-02, -1.2e-02, 3.5335e-03, -5.3391e-04, 5.005e-05, -3.1587e-06, 1.3598e-07, -3.6673e-09, 4.5946e-11),
    17: (-3.2307, -1.681e-02, 9.0462e-04, -1.4019e-04, 6.825e-05, -1.9735e-05, 2.997e-06, -2.5341e-07, 1.1324e-08, -2.0731e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
