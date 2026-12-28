"""US12197040B2/embodiment-1: miniature camera lens, 8 elements, 6.96 mm, f/1.78. RayOptics 0.9.12.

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
EPD = 6.96 / 1.78
HALF_FIELD = 37.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.83, None),  # 1: stop
    (2.6571, 1.129, (1.545, 56.1)),
    (13.9492, 0.223, None),
    (12.0636, 0.369, (1.669, 19.5)),
    (5.3003, 0.539, None),  # 5
    (64.5786, 0.371, (1.669, 19.5)),
    (28.7827, 0.165, None),
    (43.847, 0.784, (1.544, 56)),
    (-20.4194, -0.259, None),
    (0.0, 0.885, None),  # 10
    (8.6501, 0.584, (1.587, 28.3)),
    (-29.1545, 0.464, None),
    (-7.68, 0.604, (1.587, 28.3)),
    (-6.9545, 0.1, None),
    (-20.8756, 0.515, (1.587, 28.3)),  # 15
    (3.7809, 0.145, None),
    (3.3238, 0.555, (1.587, 28.3)),
    (3.2722, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.409, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.839555, 5.63535e-03, 6.60261e-04, -1.86719e-04, 1.93691e-04, -8.85955e-05, 2.05337e-05, -2.09629e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-66.1204, -5.02941e-03, 2.6291e-03, -6.67057e-04, 4.82685e-05, 9.31175e-06, -2.11583e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (20.6255, -1.58126e-02, 8.72657e-03, -1.6573e-03, -2.2389e-04, 2.60527e-04, -6.16462e-05, 5.83927e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (5.29351, -1.02119e-02, 6.84033e-03, 1.53561e-04, -2.03966e-03, 1.40808e-03, -4.35867e-04, 5.95504e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (33.0551, -2.60756e-02, 3.95675e-03, -8.57307e-03, 6.55817e-03, -3.35791e-03, 1.00184e-03, -1.16413e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (37.0641, -3.40279e-02, 1.53011e-02, -1.84558e-02, 1.34374e-02, -6.65751e-03, 2.15939e-03, -3.75331e-04, 2.61026e-05, 0.0, 0.0, 0.0, 0.0),
    8: (81.4439, -2.67118e-02, 1.58262e-02, -1.14573e-02, 6.51235e-03, -3.1739e-03, 1.22634e-03, -2.98281e-04, 3.89015e-05, -2.0742e-06, 0.0, 0.0, 0.0),
    9: (77.6809, -2.62452e-02, 8.46968e-03, -4.73455e-03, 2.65367e-03, -1.08219e-03, 2.74449e-04, -4.02263e-05, 2.95888e-06, -6.18211e-08, 0.0, 0.0, 0.0),
    11: (-60.1288, -1.37121e-02, 1.14666e-02, -1.58126e-02, 9.82802e-03, -3.87369e-03, 9.73157e-04, -1.49563e-04, 1.26667e-05, -4.46781e-07, 0.0, 0.0, 0.0),
    12: (-0.618577, -1.48612e-02, 2.5448e-02, -2.53782e-02, 1.32353e-02, -4.46308e-03, 9.99825e-04, -1.45572e-04, 1.31598e-05, -6.69543e-07, 1.46365e-08, 0.0, 0.0),
    13: (-70.1829, -2.51397e-02, 2.74075e-02, -2.20748e-02, 9.60678e-03, -2.58187e-03, 4.39113e-04, -4.6786e-05, 3.01416e-06, -1.07162e-07, 1.612e-09, 0.0, 0.0),
    14: (-99.0, -2.31892e-02, 8.13093e-03, -7.2449e-03, 3.66555e-03, -1.02191e-03, 1.69156e-04, -1.71228e-05, 1.0441e-06, -3.53344e-08, 5.11128e-10, 0.0, 0.0),
    15: (19.7767, -4.11638e-02, 7.18838e-03, -8.44105e-04, 7.98061e-05, 1.01498e-05, -4.85664e-06, 7.25231e-07, -5.82554e-08, 2.70246e-09, -6.84754e-11, 7.36433e-13, 0.0),
    16: (-65.3598, -9.46592e-03, 3.18454e-03, 1.65439e-04, -3.80455e-04, 1.04011e-04, -1.44784e-05, 1.20656e-06, -6.25936e-08, 1.98381e-09, -3.51968e-11, 2.68006e-13, 0.0),
    17: (-45.7091, 1.87219e-02, -2.41936e-02, 1.13236e-02, -2.97609e-03, 4.91754e-04, -5.38241e-05, 3.99865e-06, -2.02582e-07, 6.89154e-09, -1.50586e-10, 1.90966e-12, -1.06847e-14),
    18: (-0.67117, -2.53999e-02, -2.97245e-03, 2.13823e-03, -4.76232e-04, 6.0251e-05, -4.74397e-06, 2.32663e-07, -6.54308e-09, 6.84186e-11, 1.41696e-12, -4.98724e-14, 4.32994e-16),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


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
