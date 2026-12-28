"""US9772475B2/example-2: miniature camera lens, 7 elements, 5.86 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 5.86 / 2.1
HALF_FIELD = 38.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.247, 0.53, (1.5346, 56.1)),  # 1
    (-19.282, 0.082, None),  # 2: stop
    (-12.336, 0.25, (1.6355, 23.9)),
    (-35.693, 0.03, None),
    (21.621, 0.593, (1.5346, 56.1)),  # 5
    (-15.538, 1.104, None),
    (-2.332, 0.502, (1.6355, 23.9)),
    (-4.683, 0.04, None),
    (8.514, 0.651, (1.5346, 56.1)),
    (8.868, 0.283, None),  # 10
    (3.047, 1.022, (1.5346, 56.1)),
    (18.389, 0.63, None),
    (3.882, 1.047, (1.5346, 56.1)),
    (1.959, 0.55, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 15
    (0.0, 0.527, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.264e-02, -5.082e-03, -6.651e-04, 1.405e-04, -3.972e-05, -1.534e-05, 1.483e-05),
    2: (0.0, 1.818e-02, -4.778e-02, 2.785e-02, -8.59e-03, 1.17e-03, 4.453e-05, -1.634e-05),
    3: (0.0, 5.092e-02, -6.629e-02, 3.599e-02, -1.131e-02, 1.933e-03, -2.911e-05, -3.224e-05),
    4: (0.0, 4.735e-02, -4.459e-02, 1.663e-02, -3.167e-03, 1.456e-05, 1.926e-04, -4.147e-05),
    5: (0.0, 2.314e-02, -1.34e-02, 6.956e-03, -1.123e-03, 7.064e-05, -2.643e-05, 3.924e-06),
    6: (0.0, -1.327e-02, 2.457e-03, 1.706e-03, -7.143e-04, 6.572e-05, 1.442e-06, 4.841e-09),
    7: (0.0, -1.401e-02, 6.281e-03, 3.671e-03, -9.785e-04, -1.194e-04, 2.181e-05, 6.022e-06),
    8: (0.0, -2.634e-02, 9.741e-03, -4.836e-04, 3.794e-04, -1.563e-04, 8.296e-06, 1.995e-06),
    9: (0.0, -1.307e-02, -5.845e-05, -5.725e-05, 1.391e-06, -8.526e-06, 1.623e-06, -3.398e-07),
    10: (0.0, -2.203e-02, -1.065e-03, 1.218e-04, -3.888e-06, 6.221e-07, -6.052e-07, 1.624e-08),
    11: (0.0, -1.995e-02, -9.27e-04, -4.11e-05, -1.979e-05, 8.362e-07, 4.005e-07, -3.072e-08),
    12: (0.0, 8.237e-03, -4.14e-03, 3.346e-04, -6.21e-06, -2.274e-07, -3.262e-09, 1.169e-09),
    13: (0.0, -6.342e-02, 5.772e-03, -1.509e-04, -2.142e-06, -8.095e-08, -4.799e-09, 7.192e-10),
    14: (-3.745, -2.391e-02, 2.985e-03, -1.995e-04, 4.986e-06, 1.627e-07, -1.316e-08, 2.278e-10),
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
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
