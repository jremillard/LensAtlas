"""US10775587B2/table-2: miniature camera lens, 5 elements, 3.894 mm, f/1.89. RayOptics 0.9.12.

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
EPD = 3.894 / 1.89
HALF_FIELD = 39.535

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.412, None),  # 1: stop
    (1.369, 0.651, (1.5441, 56.12)),
    (6.505, 0.088, None),
    (-55.344, 0.215, (1.847, 23.8)),
    (7.397, 0.435, None),  # 5
    (-8.382, 0.255, (2.024, 20.41)),
    (-10.024, 0.412, None),
    (-6.086, 0.718, (1.5441, 56.12)),
    (-1.087, 0.336, None),
    (-2.583, 0.377, (1.5352, 56.12)),  # 10
    (1.87, 0.363, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.544, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.016377, -7.4167e-03, 7.1564e-02, -1.9975e-01, 3.4608e-01, -3.8271e-01, 2.5458e-01, -8.1415e-02),
    3: (-70.014, 6.2432e-03, -1.5746e-01, 6.461e-01, -1.371e+00, 1.6516e+00, -1.0795e+00, 2.9112e-01),
    4: (99.005, -9.9664e-03, 1.0464e-01, -2.787e-02, -6.2843e-02, 6.7391e-02, -8.9385e-03, -1.6333e-03),
    5: (31.155, -1.5741e-02, 6.6423e-01, -3.185e+00, 9.8108e+00, -1.7071e+01, 1.5582e+01, -5.7877e+00),
    6: (87.074, -1.7794e-01, 3.3579e-01, -1.7536e+00, 5.5376e+00, -1.0168e+01, 9.8691e+00, -3.8933e+00),
    7: (7.8801, -1.3753e-01, 3.7414e-03, 1.5635e-01, -3.9659e-01, 4.2934e-01, -1.8481e-01, 1.9001e-02),
    8: (7.3876, -7.7688e-02, 6.8501e-02, -7.5199e-02, 6.1766e-02, -2.4337e-02, 4.3987e-03, -3.0737e-04),
    9: (-0.85912, 1.5242e-01, -1.3689e-01, 1.0527e-01, -4.3231e-02, 1.071e-02, -1.535e-03, 8.6724e-05),
    10: (-9.8005, -7.3743e-02, 2.7326e-02, -3.2888e-03, 2.3675e-04, -5.6286e-05, 9.382e-06, -5.026e-07),
    11: (-12.909, -6.0845e-02, 2.3231e-02, -7.8839e-03, 1.7405e-03, -2.3914e-04, 1.8924e-05, -6.4883e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
