"""US10564394B2/example-6: wide-angle lens, 6 elements, 2.04 mm, f/2.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.04 / 2.24
HALF_FIELD = 59.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.355, (1.5348, 55.66)),  # 1
    (2.265, 0.838, None),
    (0.0, -0.072, None),  # 3: stop
    (1.514, 0.55, (1.5443, 55.86)),
    (-5.955, 0.125, None),  # 5
    (6.172, 0.22, (1.6503, 21.54)),
    (2.867, 0.11, None),
    (36.388, 0.641, (1.5348, 55.66)),
    (-0.789, 0.035, None),
    (-3.81, 0.365, (1.6391, 23.25)),  # 10
    (7.308, 0.3, None),
    (2.298, 0.38, (1.5348, 55.66)),
    (0.865, 0.5, None),
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.222, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.69505e-01, -9.80824e-02, 3.97059e-02, -1.19501e-02, 1.62839e-03, 0.0, 0.0),
    2: (0.0, 3.20721e-01, -1.07595e-01, 1.87662e-01, -1.17522e-01, 0.0, 0.0, 0.0),
    4: (0.0, 2.47869e-02, -2.99024e-01, 9.4477e-01, -2.71258e+00, 0.0, 0.0, 0.0),
    5: (0.0, -3.56643e-01, 1.65878e-01, -9.33836e-01, -2.63833e-01, 0.0, 0.0, 0.0),
    6: (0.0, -6.46652e-01, -4.28751e-01, 2.44503e+00, -8.97831e+00, 1.0542e+01, 0.0, 0.0),
    7: (0.0, -4.24558e-01, 5.58791e-01, -1.05792e+00, 7.07424e-01, 1.967e-01, 0.0, 0.0),
    8: (0.0, -2.76251e-01, 1.7002e+00, -4.30599e+00, 5.68225e+00, -4.10168e+00, 1.20191e+00, 0.0),
    9: (-3.56367, -2.76503e-01, 7.14179e-01, -6.05258e-01, -1.95804e+00, 5.71799e+00, -5.45873e+00, 1.87436e+00),
    10: (0.0, 4.27935e-01, -5.59142e-01, -5.10738e-02, 2.80629e-01, -1.2026e-01, 2.84071e-02, -4.72685e-03),
    11: (0.0, 3.04032e-01, -5.39856e-01, 3.46777e-01, -8.74799e-02, -6.69764e-03, 7.97562e-03, -1.23734e-03),
    12: (0.0, -2.77926e-01, 6.51094e-02, -1.17695e-02, 4.26886e-02, -3.11569e-02, 8.59027e-03, -8.51266e-04),
    13: (-4.51473, -1.69988e-01, 8.97879e-02, -4.67236e-02, 1.6117e-02, -2.89685e-03, 1.84517e-04, 5.3029e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
