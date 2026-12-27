"""US10564394B2/example-3: wide-angle lens, 6 elements, 1.89 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 1.89 / 2.25
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1984.021, 0.538, (1.5348, 55.66)),  # 1
    (1.962, 0.629, None),
    (0.0, -0.043, None),  # 3: stop
    (1.754, 0.584, (1.5443, 55.86)),
    (-2.754, 0.096, None),  # 5
    (-177.042, 0.21, (1.6503, 21.54)),
    (6.45, 0.11, None),
    (-11.527, 0.645, (1.5348, 55.66)),
    (-0.666, 0.035, None),
    (-2.64, 0.31, (1.6391, 23.25)),  # 10
    (15.473, 0.149, None),
    (1.966, 0.398, (1.5348, 55.66)),
    (0.773, 0.29, None),
    (0.0, 0.145, (1.5168, 64.2)),
    (0.0, 0.525, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.43539e-01, -8.83772e-02, 4.82799e-02, -1.64677e-02, 2.28611e-03, 0.0, 0.0),
    2: (0.0, 3.90095e-01, -2.67894e-01, 6.80042e-01, -3.79474e-01, 0.0, 0.0, 0.0),
    4: (0.0, 4.33654e-03, -6.41647e-01, 1.97997e+00, -6.3576e+00, 0.0, 0.0, 0.0),
    5: (0.0, -6.46283e-01, 9.17502e-01, -2.45505e+00, 6.3585e-01, 0.0, 0.0, 0.0),
    6: (0.0, -8.26642e-01, 4.96005e-01, 1.25283e+00, -7.75115e+00, 1.0542e+01, 0.0, 0.0),
    7: (0.0, -3.86847e-01, 8.88156e-01, -1.51335e+00, 9.44637e-01, 1.967e-01, 0.0, 0.0),
    8: (0.0, -2.55928e-01, 1.76492e+00, -4.22142e+00, 5.51485e+00, -4.10168e+00, 1.20191e+00, 0.0),
    9: (-3.16023, -2.54785e-01, 6.34072e-01, -1.33848e-01, -2.34264e+00, 5.71799e+00, -5.45873e+00, 1.87436e+00),
    10: (0.0, 5.56199e-01, -6.12178e-01, 1.08046e-01, 1.71282e-01, -1.20888e-01, 2.84071e-02, -4.72685e-03),
    11: (0.0, 4.16255e-01, -5.72207e-01, 3.38187e-01, -8.46553e-02, -6.23633e-03, 8.00436e-03, -1.26107e-03),
    12: (0.0, -1.72099e-01, -5.6364e-03, -3.18739e-03, 4.51248e-02, -3.21187e-02, 8.8435e-03, -8.93978e-04),
    13: (-4.65433, -1.25077e-01, 6.58266e-02, -4.2103e-02, 1.62408e-02, -2.8827e-03, 8.1554e-05, 2.32413e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
