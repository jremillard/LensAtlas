"""US12265280B2/embodiment-1: miniature camera lens, 7 elements, 6.391 mm, f/1.79. RayOptics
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
EPD = 6.391 / 1.79
HALF_FIELD = 42.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.851, None),  # 1: stop
    (2.175, 0.996, (1.4959, 81.65)),
    (7.287, 0.241, None),
    (12.816, 0.238, (1.67, 19.39)),
    (7.332, 0.388, None),  # 5
    (27.872, 0.278, (1.661, 20.53)),
    (15.524, 0.215, None),
    (57.289, 0.407, (1.5346, 55.69)),
    (2202.785, 0.568, None),
    (4.81, 0.35, (1.5672, 37.28)),  # 10
    (4.428, 0.467, None),
    (3.209, 0.513, (1.5444, 55.82)),
    (17.921, 0.983, None),
    (-2.167, 0.426, (1.5346, 55.69)),
    (-56.6, 0.305, None),  # 15
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.515, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.73373, 2.8703e-03, 2.4333e-02, -4.8941e-02, 6.1354e-02, -4.7201e-02, 2.27e-02, -6.6549e-03, 1.0892e-03, -7.6473e-05),
    3: (-77.542, 1.6428e-02, -1.2384e-02, 1.136e-02, -9.2475e-03, 6.1357e-03, -2.9891e-03, 9.5726e-04, -1.748e-04, 1.3171e-05),
    4: (54.646, -1.7289e-02, 2.8489e-02, -2.6946e-02, 2.9405e-02, -2.3237e-02, 1.2154e-02, -3.9924e-03, 7.74e-04, -7.0299e-05),
    5: (18.127, -1.0071e-02, 1.628e-02, -4.7595e-03, 1.8408e-02, -3.9028e-02, 4.2224e-02, -2.4913e-02, 7.7352e-03, -9.7411e-04),
    6: (-15.947, -4.9106e-02, 2.3036e-02, -2.7843e-02, 2.4503e-02, -1.6285e-02, 1.0849e-02, -6.5517e-03, 2.4795e-03, -3.859e-04),
    7: (-98.999, -5.2083e-02, 3.114e-02, -2.5514e-02, -5.6455e-03, 3.5077e-02, -3.3501e-02, 1.5429e-02, -3.4974e-03, 3.0821e-04),
    8: (-258.64, -4.71e-02, 2.3636e-03, 4.692e-02, -1.1228e-01, 1.2246e-01, -7.5173e-02, 2.6603e-02, -5.018e-03, 3.8883e-04),
    9: (-435.0, -5.5774e-02, 4.5104e-02, -5.0392e-02, 3.5593e-02, -1.6861e-02, 5.3708e-03, -1.1272e-03, 1.4475e-04, -8.5229e-06),
    10: (-7.3403, -8.8171e-02, 4.2686e-02, -1.438e-02, -4.2256e-04, 1.8812e-03, -6.4854e-04, 9.7217e-05, -5.4137e-06, -7.7429e-09),
    11: (-15.726, -1.062e-01, 4.9346e-02, -2.178e-02, 8.0256e-03, -2.5963e-03, 6.2583e-04, -9.2565e-05, 7.2868e-06, -2.3344e-07),
    12: (-1.8061, -1.6416e-02, -1.3544e-02, 4.9648e-03, -1.1881e-03, 2.0105e-04, -2.1327e-05, 1.3265e-06, -4.4235e-08, 6.1091e-10),
    13: (6.2009, 3.943e-02, -2.8075e-02, 8.0681e-03, -1.429e-03, 1.628e-04, -1.1569e-05, 4.7203e-07, -9.2158e-09, 4.8214e-11),
    14: (-2.3574, -1.0267e-02, 2.6881e-04, 1.0463e-03, -2.3876e-04, 2.5687e-05, -1.6026e-06, 5.9739e-08, -1.2416e-09, 1.1098e-11),
    15: (-218.74, -1.7308e-02, 3.629e-03, -5.511e-04, 3.2176e-05, 1.8715e-06, -3.8665e-07, 2.3149e-08, -6.338e-10, 6.7393e-12),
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
