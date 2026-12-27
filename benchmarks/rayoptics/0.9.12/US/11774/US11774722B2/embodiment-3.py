"""US11774722B2/embodiment-3: miniature camera lens, 9 elements, 6.549 mm, f/1.95. RayOptics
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
EPD = 6.549 / 1.95
HALF_FIELD = 43.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.454, None),  # 1: stop
    (3.575, 0.451, (1.5444, 55.82)),
    (6.803, 0.479, None),
    (61.833, 0.15, (1.5444, 55.82)),
    (5.678, 0.026, None),  # 5
    (6.586, 0.213, (1.6613, 20.37)),
    (11.514, 0.331, None),
    (12.345, 0.667, (1.5444, 55.82)),
    (-4.083, 0.067, None),
    (-2.976, 0.235, (1.6613, 20.37)),  # 10
    (-6.195, 0.103, None),
    (-7.765, 1.007, (1.5444, 55.82)),
    (-5.268, 0.04, None),
    (3.301, 0.819, (1.5347, 55.64)),
    (3.932, 1.814, None),  # 15
    (5.352, 0.577, (1.6613, 20.37)),
    (4.53, 0.913, None),
    (7.244, 0.662, (1.6359, 23.82)),
    (3.125, 0.411, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.123, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.39566, 4.4865e-04, -1.5716e-04, 2.9218e-03, -5.4006e-03, 5.3911e-03, -3.1444e-03, 1.0861e-03, -2.0545e-04, 1.6599e-05),
    3: (4.7159, -2.4294e-03, 1.6714e-03, -2.8185e-03, 2.2389e-03, -1.5519e-03, 8.5524e-04, -3.1849e-04, 6.9651e-05, -6.5754e-06),
    4: (99.0, -4.3846e-02, 5.4217e-02, -8.6074e-02, 7.6559e-02, -4.4497e-02, 1.7812e-02, -4.7236e-03, 7.4001e-04, -5.1629e-05),
    5: (-109.28, -8.792e-02, 1.7997e-01, -2.3439e-01, 1.7705e-01, -8.3899e-02, 2.5249e-02, -4.5924e-03, 4.3952e-04, -1.4949e-05),
    6: (-66.44, -8.7451e-02, 1.7889e-01, -2.173e-01, 1.7557e-01, -9.4234e-02, 3.2931e-02, -7.2236e-03, 9.0599e-04, -4.9599e-05),
    7: (-60.798, -1.6997e-02, 1.993e-02, -2.3871e-02, 2.5781e-02, -1.6833e-02, 6.3296e-03, -1.3888e-03, 1.6709e-04, -8.5059e-06),
    8: (-83.095, -5.3892e-03, -2.0307e-03, -6.1046e-03, 6.8569e-03, -5.1642e-03, 2.4592e-03, -7.635e-04, 1.3643e-04, -9.9854e-06),
    9: (2.7208, 2.5704e-02, -5.4685e-02, 3.3996e-02, -1.0466e-03, -1.0848e-02, 6.7422e-03, -1.9409e-03, 2.8183e-04, -1.6442e-05),
    10: (-12.839, 1.5756e-02, -6.3294e-02, 4.9419e-02, -1.5414e-02, -2.0948e-03, 3.2931e-03, -1.0785e-03, 1.5741e-04, -8.8242e-06),
    11: (-71.893, -1.3502e-02, 1.2127e-03, -8.9485e-04, 3.475e-04, 2.0395e-04, -1.4183e-04, 3.1698e-05, -3.1322e-06, 1.1655e-07),
    12: (0.742, -3.847e-02, 2.6077e-02, -1.893e-02, 9.7029e-03, -2.8593e-03, 4.9385e-04, -4.9948e-05, 2.7512e-06, -6.3887e-08),
    13: (2.6853, -2.454e-02, 8.2143e-03, -2.461e-03, 7.7976e-04, -1.9756e-04, 3.1402e-05, -2.8581e-06, 1.3635e-07, -2.646e-09),
    14: (-1.5582, -5.6562e-03, -8.1166e-04, 5.4458e-04, -1.5693e-04, 2.2678e-05, -1.806e-06, 7.6901e-08, -1.4514e-09, 4.1977e-12),
    15: (-6.742, 2.7975e-02, -1.16e-02, 3.3645e-03, -6.9127e-04, 9.5952e-05, -8.7639e-06, 5.0532e-07, -1.6703e-08, 2.4107e-10),
    16: (-2.025, -1.9649e-02, 3.8181e-03, -9.0118e-04, 1.0781e-04, -2.409e-06, -1.1174e-06, 1.5491e-07, -8.3771e-09, 1.6766e-10),
    17: (-13.474, -1.4559e-02, 2.7787e-03, -6.404e-04, 5.8262e-05, 1.9396e-07, -6.2354e-07, 6.7241e-08, -3.0096e-09, 4.8747e-11),
    18: (-60.44, -3.6856e-02, -1.4921e-04, 2.5703e-03, -8.1684e-04, 1.3042e-04, -1.2089e-05, 6.5938e-07, -1.9635e-08, 2.458e-10),
    19: (-3.7215, -3.73e-02, 8.2532e-03, -1.2151e-03, 1.2075e-04, -8.0156e-06, 3.4887e-07, -9.5759e-09, 1.5081e-10, -1.042e-12),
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
