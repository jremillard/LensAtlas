"""US11262547B2/embodiment-1: miniature camera lens, 7 elements, 4.923 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.923 / 2
HALF_FIELD = 38.565

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.256, None),  # 1: stop
    (2.282, 0.519, (1.5444, 55.82)),
    (4.787, 0.055, None),
    (3.603, 0.349, (1.5444, 55.82)),
    (8.115, 0.177, None),  # 5
    (105.956, 0.282, (1.7278, 40.36)),
    (12.985, 0.174, None),
    (-45.196, 0.801, (1.661, 20.53)),
    (19.377, 0.517, None),
    (3.547, 0.262, (1.6359, 23.82)),  # 10
    (2.176, 0.055, None),
    (2.026, 0.483, (1.5444, 55.82)),
    (4.594, 0.239, None),
    (2.311, 1.075, (1.5346, 55.69)),
    (1.663, 0.535, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.485, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.19471, -1.5356e-02, -4.9658e-03, -6.292e-03, -7.3913e-04, -1.4714e-04, 8.7883e-04, -3.1054e-04),
    3: (-47.998, -6.8527e-02, 3.5331e-02, -1.3816e-02, 6.8962e-03, -1.6161e-03, 9.6838e-05, -3.4603e-04),
    4: (2.4489, -1.3101e-01, 8.3312e-02, -2.4359e-02, 9.4342e-03, -4.0578e-03, 1.4417e-03, -1.2016e-03),
    5: (-32.453, -5.6011e-02, -1.2694e-02, 6.4063e-02, -9.8507e-02, 7.6273e-02, -2.9841e-02, 4.9736e-03),
    6: (446.43, -7.9179e-02, 8.7878e-02, -1.555e-01, 1.8577e-01, -1.1686e-01, 3.9341e-02, -4.1358e-03),
    7: (-3175.3, -8.2559e-02, 1.0202e-01, -1.8773e-01, 1.9166e-01, -1.031e-01, 2.8285e-02, -2.8322e-03),
    8: (447.43, -1.2241e-01, 8.2878e-02, -1.1027e-01, 6.7791e-02, -1.8663e-02, 2.6637e-03, -2.0121e-03),
    9: (150.75, -5.3126e-02, 4.0521e-02, -3.1037e-02, 1.1253e-02, 9.8491e-04, -1.2596e-03, 1.8581e-04),
    10: (-290.07, 1.856e-02, -1.4373e-02, 3.879e-02, -4.1964e-02, 1.8873e-02, -3.9126e-03, 2.9837e-04),
    11: (-14.637, -8.9405e-02, 5.5888e-02, 1.5105e-02, -3.2629e-02, 1.4352e-02, -2.693e-03, 1.8787e-04),
    12: (-3.8745, 1.8898e-02, -1.0421e-01, 9.0571e-02, -4.1257e-02, 9.8068e-03, -1.1604e-03, 5.4752e-05),
    13: (-455.49, 8.523e-02, -1.2741e-01, 7.5697e-02, -2.5307e-02, 4.7324e-03, -4.58e-04, 1.7836e-05),
    14: (-11.132, -1.4959e-01, 4.7396e-02, -5.038e-03, -1.8357e-04, 8.6667e-05, -7.0637e-06, 1.8589e-07),
    15: (-3.6099, -8.7199e-02, 3.5114e-02, -8.3003e-03, 1.1655e-03, -9.6637e-05, 4.4013e-06, -8.5487e-08),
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
