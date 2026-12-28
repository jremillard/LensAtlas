"""US12055792B2/table-1: miniature camera lens, 7 elements, 5.13 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.13 / 1.8
HALF_FIELD = 41.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.91, 0.861, (1.544, 56.1)),  # 1: stop
    (7.32, 0.138, None),
    (14.62, 0.2, (1.68, 18.4)),
    (5.49, 0.541, None),
    (-12.85, 0.269, (1.646, 23.5)),  # 5
    (-4.23, 0.026, None),
    (34.7, 0.23, (1.68, 18.4)),
    (6.64, 0.591, None),
    (-1.92, 0.28, (1.641, 23.9)),
    (-2.47, 0.025, None),  # 10
    (3.35, 0.822, (1.544, 56.1)),
    (-12.7, 0.746, None),
    (-6.45, 0.33, (1.544, 56.1)),
    (3.37, 0.181, None),
    (0.0, 0.11, (1.514, 64.1)),  # 15
    (0.0, 0.65, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.2447, 5.8e-03, -6.7e-03, 4.12e-02, -8.97e-02, 1.106e-01, -8.1e-02, 3.49e-02, -8.2e-03, 8e-04),
    2: (-9.1953, 3.7e-03, -1.97e-02, 4.97e-02, -8.37e-02, 8.83e-02, -5.9e-02, 2.4e-02, -5.4e-03, 5e-04),
    3: (-15.41, 1.66e-02, -3.41e-02, 1.326e-01, -2.989e-01, 4.305e-01, -3.89e-01, 2.146e-01, -6.59e-02, 8.6e-03),
    4: (14.167, 2.76e-02, -9.05e-02, 4.287e-01, -1.1938e+00, 2.0873e+00, -2.2897e+00, 1.5351e+00, -5.749e-01, 9.25e-02),
    5: (92.938, 1.3e-02, -5.2e-03, -1.42e-01, 2.9e-01, -3.33e-01, 1.948e-01, -3.46e-02, -1.46e-02, 5.9e-03),
    6: (-24.378, 1.843e-01, -6.666e-01, 1.2126e+00, -1.5604e+00, 1.3633e+00, -7.951e-01, 3.041e-01, -7.01e-02, 7.5e-03),
    7: (-99.0, 1.328e-01, -6.515e-01, 1.1954e+00, -1.4881e+00, 1.2515e+00, -6.719e-01, 2.192e-01, -3.96e-02, 3e-03),
    8: (-75.47, -1.95e-02, -7.56e-02, 9.24e-02, -8.86e-02, 7.07e-02, -3.89e-02, 1.34e-02, -2.6e-03, 2e-04),
    9: (-4.9231, 8.86e-02, -1.076e-01, 1.044e-01, -6.88e-02, 3.02e-02, -9.7e-03, 2.2e-03, -3e-04, 2e-05),
    10: (-1.9842, 4.99e-02, -7.32e-02, 6.73e-02, -2.27e-02, -1.7e-03, 3.4e-03, -1e-03, 1e-04, -6e-06),
    11: (-1.9842, 4.99e-02, -7.32e-02, 6.73e-02, -2.27e-02, -1.7e-03, 3.4e-03, -1e-03, 1e-04, -6e-06),
    12: (-91.63, 5.32e-02, -4.25e-02, 1.35e-02, -1.4e-03, -4e-04, 2e-04, -3e-05, 2e-06, -5e-08),
    13: (0.8052, -4.11e-02, -1.2e-03, 4.2e-03, -8e-04, 6e-05, -2e-08, -3e-07, 2e-08, -3e-10),
    14: (-13.423, -4.44e-02, 6.9e-03, -1e-04, -2e-04, 5e-05, -6e-06, 4e-07, -1e-08, 2e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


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
# From surface 14, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[13:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
