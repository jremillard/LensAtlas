"""US10295794B2/embodiment-1: miniature camera lens, 7 elements, 3.689 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.689 / 1.9
HALF_FIELD = 37.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.264, None),  # 1: stop
    (1.942, 0.542, (1.545, 54.6)),
    (41.896, 0.03, None),
    (3.082, 0.253, (1.661, 20.4)),
    (2.063, 0.35, None),  # 5
    (18.095, 0.245, (1.64, 23.5)),
    (38.687, 0.083, None),
    (-12.769, 0.783, (1.545, 54.6)),
    (-11.88, 0.032, None),
    (10.213, 0.255, (1.64, 23.5)),  # 10
    (5.471, 0.166, None),
    (1.944, 0.802, (1.535, 56.1)),
    (-10.582, 0.277, None),
    (13.74130207, 0.239, (1.704, 39.4)),
    (1.69667908, 0.252, None),  # 15
    (0.0, 0.11, (1.704, 39.38)),
    (0.0, 0.486, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.025189, -2.0458e-03, 1.2313e-01, -5.1211e-01, 1.2659e+00, -1.9523e+00, 1.9191e+00, -1.1454e+00, 3.646e-01, -4.478e-02),
    3: (1110.5, -7.3795e-02, 3.1947e-01, -9.3927e-01, 2.4763e+00, -4.9399e+00, 6.4809e+00, -5.2668e+00, 2.4285e+00, -4.9426e-01),
    4: (-33.112, -6.8647e-02, 3.6589e-01, -1.6429e+00, 5.7558e+00, -1.3852e+01, 2.1313e+01, -2.0177e+01, 1.0706e+01, -2.4286e+00),
    5: (2.4392, -1.702e-01, 4.7897e-02, -7.142e-02, 2.5417e-01, -8.8074e-01, 1.0975e+00, -5.6453e-01, -3.0923e-02, 1.0516e-01),
    6: (0.0, -1.5712e-01, -4.0489e-02, -7.1163e-03, 9.2954e-02, -3.118e-01, 2.3163e-01, 3.8189e-02, -9.6132e-02, 4.9514e-02),
    7: (1110.6, -7.3057e-02, -2.3858e-01, 5.1999e-01, -1.4328e+00, 3.2578e+00, -4.7682e+00, 4.1531e+00, -1.9016e+00, 3.4816e-01),
    8: (-54.862, 4.6356e-02, -1.1658e-01, 5.5822e-02, 3.3053e-03, 1.2128e-02, -9.3991e-03, 0.0, 0.0, 0.0),
    9: (30.593, -1.0756e-01, 1.6145e-02, -7.8259e-04, 6.471e-03, -4.6284e-03, 1.404e-03, 0.0, 0.0, 0.0),
    10: (0.0, -1.1391e-01, 4.1467e-02, -1.2975e-02, 5.1862e-03, -2.6528e-04, -9.5556e-04, 0.0, 0.0, 0.0),
    11: (-1000.1, -8.1808e-02, 8.4631e-02, -7.7316e-02, 8.4483e-02, -5.7375e-02, 1.9968e-02, -2.7744e-03, -1.7939e-04, 6.9748e-05),
    12: (-38.758, 1.0858e-01, -3.0407e-01, 4.1505e-01, -3.5588e-01, 1.8354e-01, -5.4509e-02, 8.1209e-03, -4.1801e-04, 2.1402e-06),
    13: (0.0, 3.2137e-02, 5.9692e-03, -1.9211e-02, 6.5856e-03, -5.1906e-04, -2.3435e-04, 5.6774e-05, -1.809e-06, -2.5652e-07),
    14: (21.269, -2.4667e-01, 1.3231e-01, -3.907e-02, 7.3367e-03, -8.402e-04, 5.8168e-05, -3.9127e-06, 2.6371e-07, -1.2206e-09),
    15: (-0.7123, -2.8663e-01, 1.6739e-01, -7.9604e-02, 2.6475e-02, -5.6044e-03, 6.9824e-04, -4.4052e-05, 6.9473e-07, 3.566e-08),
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
