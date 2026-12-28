"""US10209491B1/embodiment-1: miniature camera lens, 7 elements, 4.452 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.452 / 2
HALF_FIELD = 38.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.214, None),  # 1: stop
    (2.696, 0.542, (1.7554, 51.71)),
    (6.854, 0.124, None),
    (10.435, 0.349, (1.6355, 21.7)),
    (5.458, 0.298, None),  # 5
    (12.081, 0.374, (1.6541, 23.97)),
    (53.655, 0.169, None),
    (232.661, 0.599, (1.5449, 55.93)),
    (-6.868, 0.219, None),
    (-1.84, 0.341, (1.6355, 21.7)),  # 10
    (-3.652, 0.048, None),
    (2.463, 0.75, (1.5449, 55.93)),
    (4.899, 0.432, None),
    (2.331, 0.77, (1.7, 22)),
    (1.892, 0.465, None),  # 15
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.47, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.41999, -9.4747e-03, 1.2151344e-02, -1.6960897e-02, 1.189284e-02, -5.586349e-03, 1.263419e-03, -1.44851e-04),
    3: (-20.535, -3.644098e-02, 4.0002684e-02, -3.4764964e-02, 1.7512548e-02, -5.49588e-03, 6.92767e-04, -3.87e-05),
    4: (-5.9055, -9.3346406e-02, 9.8274738e-02, -7.4941853e-02, 4.2125946e-02, -1.5503723e-02, 3.483061e-03, -3.27478e-04),
    5: (3.7796, -8.1567585e-02, 8.0626643e-02, -7.3768449e-02, 5.062072e-02, -2.3105523e-02, 5.864812e-03, -6.20187e-04),
    6: (-125.25, -4.7919628e-02, 7.233718e-03, -9.514568e-03, 4.671539e-03, -1.15344e-03, 2.08212e-04, -3.36e-05),
    7: (-16087.0, -3.6805547e-02, 2.645416e-03, -4.824031e-03, 3.642227e-03, -7.2775e-04, 2.08212e-04, -3.36e-05),
    8: (-16061.0, -3.8568602e-02, 6.60705e-04, -6.144786e-03, 4.579305e-03, -1.094254e-03, 2.08212e-04, -3.36e-05),
    9: (10.11, -3.2081768e-02, 6.396082e-03, -1.2549913e-02, 4.74773e-03, 1.364965e-03, -1.046381e-03, 1.63018e-04),
    10: (-2.0909, 1.2655759e-02, 6.777309e-03, -2.3966197e-02, 1.8872166e-02, -5.913356e-03, 6.93048e-04, -9.2e-06),
    11: (0.86932, 1.092739e-02, -2.6340311e-02, 1.9711108e-02, -5.745101e-03, 1.041067e-03, -1.14926e-04, 6.62e-06),
    12: (-7.2311, 3.5067953e-02, -3.4688954e-02, 1.3214633e-02, -3.556376e-03, 5.32943e-04, -3.11e-05, -1.91e-08),
    13: (-72.994, 3.2472639e-02, -1.4045937e-02, 1.332758e-03, -8.61e-05, 5.06e-06, -9.3e-08, 7.42e-10),
    14: (-1.6622, -1.2102593e-01, 2.5149341e-02, -3.268676e-03, 2.22056e-04, -2.16e-06, -2.96e-07, 1.13e-08),
    15: (-0.94847, -1.0661842e-01, 2.7622288e-02, -5.834063e-03, 8.50427e-04, -7.55e-05, 3.59e-06, -6.95e-08),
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
