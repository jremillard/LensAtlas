"""US10996438B2/embodiment-1: miniature camera lens, 5 elements, 5.59 mm. RayOptics 0.9.12.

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
EPD = 5.59 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 22.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.4461, None),  # 1: stop
    (1.4329, 0.6889, (1.546, 56.11)),
    (-14.3853, 0.0689, None),
    (-44.8622, 0.2, (1.666, 20.41)),
    (3.7236, 0.9078, None),  # 5
    (-8.8827, 0.2, (1.546, 56.11)),
    (6.929, 0.7513, None),
    (-20.8201, 0.4016, (1.666, 20.41)),
    (-4.5035, 0.4246, None),
    (-2.0922, 0.4223, (1.546, 56.11)),  # 10
    (-93.4964, 0.0423, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.6237, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.909, 3.56e-02, 2.6012e-03, 4.65e-02, -1.624e-01, 3.409e-01, 4.085e-01, 2.583e-01, -6.82e-02),
    3: (-26.0563, 7.5536e-03, -8.91e-02, 4.444e-01, -1.2267e+00, 1.956e+00, 4.8087e+00, 9.042e-01, 4.914e-01),
    4: (-96.8496, -1.666e-04, -1.451e-01, 8.67e-01, -2.6942e+00, 4.876e+00, -5.0892e+00, 2.8505e+00, -6.649e-01),
    5: (0.9038, 1.07e-02, -1.038e-01, 7.179e-01, -2.505e+00, 5.1778e+00, -6.1968e+00, 3.991e+00, 4.0784e+00),
    6: (89.3317, -3.45e-02, -2.842e-01, 1.7139e+00, -6.8422e+00, 1.6812e+01, -2.5282e+01, 2.1028e+01, -7.4561e+04),
    7: (36.9521, -3.689e-03, -2.34e-02, 8.87e-02, 9.09e-02, -5.998e-01, 9.108e-01, -6.044e-01, 1.429e-01),
    8: (99.0, -8.903e-03, -1.864e-01, 3.806e-01, -5.786e-01, 5.624e-01, -3.181e-01, 9.65e-02, 4.22e-02),
    9: (3.28, 4.1e-02, -2.238e-01, 4.005e-01, 4.9e-01, 3.767e-01, 4.703e-01, 4.14e-02, 4.195e-03),
    10: (-0.1227, -4.37e-02, 8.15e-02, -1.04e-02, -3.95e-02, 3.75e-02, 4.55e-02, 3.1998e-03, -2.671e-04),
    11: (99.0, -1.884e-01, 2.132e-01, -1.717e-01, 9.24e-02, -3.2e-02, 6.5775e-03, -6.77e-04, 2.2985e-05),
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
