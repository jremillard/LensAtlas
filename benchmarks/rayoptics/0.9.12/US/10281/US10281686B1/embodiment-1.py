"""US10281686B1/embodiment-1: miniature camera lens, 7 elements, 4.641 mm, f/1.89. RayOptics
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
EPD = 4.641 / 1.89
HALF_FIELD = 36.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.433, None),  # 1: stop
    (1.756, 0.484, (1.544, 56)),
    (3.064, 0.03, None),
    (2.705, 0.464, (1.544, 56)),
    (6.097, 0.023, None),  # 5
    (5.134, 0.257, (1.923, 20.9)),
    (2.967, 0.23, None),
    (6.924, 0.348, (1.544, 56)),
    (42.965, 0.455, None),
    (-12.001, 0.342, (2.022, 29.1)),  # 10
    (-10.978, 0.372, None),
    (8.835, 0.801, (1.544, 56)),
    (-5.206, 0.299, None),
    (-10.13660798, 0.31, (1.535, 56)),
    (1.788813161, 0.5, None),  # 15
    (0.0, 0.21, (1.516, 64.16)),
    (0.0, 0.154, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.45105, 3.4023e-03, -5.2177e-03, 6.4836e-03, -1.1675e-02, 9.0187e-03, -3.0558e-03, 1.8513e-04),
    3: (-1.0937, 2.4185e-03, -4.2017e-02, 6.5164e-02, -2.4557e-02, 0.0, 0.0, 0.0),
    4: (2.6996, 2.6757e-03, -4.5275e-02, 7.1708e-02, -2.7027e-02, 0.0, 0.0, 0.0),
    5: (17.351, -8.1761e-02, 7.5535e-02, -1.4098e-01, 2.5307e-01, -2.716e-01, 1.5212e-01, -3.4291e-02),
    6: (14.271, -8.366e-02, 7.721e-02, -1.0684e-01, 1.9565e-01, -2.274e-01, 1.3935e-01, -3.4577e-02),
    7: (6.1648, -4.1975e-02, 5.1017e-02, -1.2407e-01, 2.9924e-01, -4.3164e-01, 3.2908e-01, -1.0225e-01),
    8: (12.854, -3.1306e-02, -5.3495e-02, 1.471e-01, -4.0935e-01, 5.9647e-01, -4.6399e-01, 1.5237e-01),
    9: (-99.0, -2.847e-02, -2.6945e-02, 3.0151e-02, -8.1932e-02, 9.226e-02, -5.877e-02, 1.7292e-02),
    10: (-98.716, -6.4185e-02, -4.0054e-02, 1.1623e-01, -1.4775e-01, 1.0815e-01, -4.3077e-02, 7.0637e-03),
    11: (-71.038, -7.5759e-02, -4.3142e-02, 1.044e-01, -9.8612e-02, 5.622e-02, -1.7387e-02, 2.1787e-03),
    12: (-13.345, -9.1825e-03, -1.1981e-01, 9.0416e-02, -4.9667e-02, 2.199e-02, -6.2351e-03, 7.5608e-04),
    13: (-90.0, 9.4806e-02, -1.164e-01, 5.5516e-02, -1.4647e-02, 2.2135e-03, -1.8093e-04, 6.2964e-06),
    14: (4.6176, -1.2655e-01, 5.9007e-02, -1.4117e-02, 2.1886e-03, -2.1897e-04, 1.2645e-05, -3.1394e-07),
    15: (-12.587, -9.4123e-02, 3.4857e-02, -6.9789e-03, 5.3041e-04, 2.8906e-05, -6.7408e-06, 2.8544e-07),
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
