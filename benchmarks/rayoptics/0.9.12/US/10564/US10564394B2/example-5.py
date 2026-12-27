"""US10564394B2/example-5: wide-angle lens, 6 elements, 2.03 mm, f/2.23. RayOptics 0.9.12.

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
EPD = 2.03 / 2.23
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.355, (1.5348, 55.66)),  # 1
    (2.245, 0.846, None),
    (0.0, -0.064, None),  # 3: stop
    (1.543, 0.562, (1.5443, 55.86)),
    (-4.878, 0.125, None),  # 5
    (5.402, 0.23, (1.6503, 21.54)),
    (2.674, 0.11, None),
    (43.709, 0.629, (1.5348, 55.66)),
    (-0.77, 0.035, None),
    (-3.328, 0.365, (1.6391, 23.25)),  # 10
    (8.919, 0.281, None),
    (2.717, 0.38, (1.5348, 55.66)),
    (0.896, 0.4, None),
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.317, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.72875e-01, -1.08661e-01, 4.63623e-02, -1.34416e-02, 1.73868e-03, 0.0, 0.0),
    2: (0.0, 3.20721e-01, -1.05164e-01, 1.24568e-01, -6.53543e-02, 0.0, 0.0, 0.0),
    4: (0.0, 5.88135e-03, -3.11728e-01, 9.08916e-01, -2.76101e+00, 0.0, 0.0, 0.0),
    5: (0.0, -3.90211e-01, 3.43197e-01, -1.28559e+00, 7.27879e-02, 0.0, 0.0, 0.0),
    6: (0.0, -6.47512e-01, -2.66901e-01, 2.49035e+00, -9.45186e+00, 1.0542e+01, 0.0, 0.0),
    7: (0.0, -4.11872e-01, 5.93659e-01, -1.06887e+00, 5.54355e-01, 1.967e-01, 0.0, 0.0),
    8: (0.0, -2.70368e-01, 1.73821e+00, -4.33791e+00, 5.68448e+00, -4.10168e+00, 1.20191e+00, 0.0),
    9: (-3.26363, -2.10367e-01, 6.12589e-01, -4.87581e-01, -1.99787e+00, 5.71799e+00, -5.45873e+00, 1.87436e+00),
    10: (0.0, 4.46342e-01, -5.73026e-01, -4.61254e-02, 2.6899e-01, -1.2026e-01, 2.84071e-02, -4.72685e-03),
    11: (0.0, 3.14351e-01, -5.39626e-01, 3.43589e-01, -8.77252e-02, -6.14956e-03, 8.1503e-03, -1.33079e-03),
    12: (0.0, -2.41376e-01, 4.85809e-02, -8.64242e-03, 4.35727e-02, -3.15635e-02, 8.641e-03, -8.53991e-04),
    13: (-4.82616, -1.70148e-01, 9.37351e-02, -5.01025e-02, 1.64341e-02, -2.76239e-03, 1.82605e-04, 1.15576e-06),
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
