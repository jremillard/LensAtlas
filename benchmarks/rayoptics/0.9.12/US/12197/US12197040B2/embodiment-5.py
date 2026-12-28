"""US12197040B2/embodiment-5: miniature camera lens, 8 elements, 6.78 mm, f/1.77. RayOptics 0.9.12.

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
EPD = 6.78 / 1.77
HALF_FIELD = 40.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.836, None),  # 1: stop
    (2.6305, 1.118, (1.545, 56.1)),
    (12.3492, 0.032, None),
    (8.3657, 0.32, (1.686, 18.4)),
    (4.9819, 0.628, None),  # 5
    (27.027, 0.35, (1.686, 18.4)),
    (16.7355, 0.29, None),
    (-31.25, 0.734, (1.544, 56)),
    (12.8205, 0.156, None),
    (3.2625, 0.522, (1.562, 44.6)),  # 10
    (20.203, 0.879, None),
    (-4.4509, 0.52, (1.544, 56)),
    (-5.0417, 0.146, None),
    (4.4845, 0.56, (1.544, 56)),
    (1.9512, -0.35, None),  # 15
    (0.0, 0.5, None),
    (2.3622, 0.55, (1.566, 37.4)),
    (2.5531, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.437, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.690038, 5.42092e-03, 9.38893e-04, -4.69706e-04, 4.47881e-04, -1.84567e-04, 3.95478e-05, -3.49635e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-9.87151, -2.20039e-02, 2.11257e-02, -9.02202e-03, 1.89583e-03, -1.20881e-04, -7.78599e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (7.85874, -2.53265e-02, 2.11312e-02, -8.20198e-03, 1.51516e-03, -2.14496e-05, -9.71175e-06, -3.8564e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (2.0678, -5.77387e-03, 3.06611e-03, 3.34122e-03, -5.21649e-03, 3.39896e-03, -1.07708e-03, 1.45111e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0606487, -1.97917e-02, -1.05266e-02, 8.06144e-03, -5.8944e-03, 2.52469e-03, -5.0365e-04, 4.48986e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (50.2936, -1.45631e-02, -1.00194e-02, 6.43731e-03, -3.40999e-03, 7.01919e-04, 2.27163e-04, -1.0332e-04, 1.1111e-05, 0.0, 0.0, 0.0, 0.0),
    8: (-1.0, -4.47711e-03, -1.46745e-03, 5.26633e-03, -5.36494e-03, 2.13234e-03, -3.65249e-04, 2.30616e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-63.5128, -7.18441e-02, 3.07787e-02, -1.15416e-02, 3.15386e-03, -6.26584e-04, 7.6808e-05, -3.86302e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-13.486, -4.43064e-03, -2.69481e-03, -4.16772e-03, 3.61517e-03, -1.66459e-03, 4.55099e-04, -7.32852e-05, 6.35763e-06, -2.25932e-07, 0.0, 0.0, 0.0),
    11: (10.4908, 2.08942e-02, -9.57007e-03, -2.35175e-03, 2.68268e-03, -1.03684e-03, 2.31387e-04, -3.16556e-05, 2.62984e-06, -1.22865e-07, 2.4954e-09, 0.0, 0.0),
    12: (-54.014, -2.29092e-02, 1.64695e-02, -1.20831e-02, 4.93379e-03, -1.16295e-03, 1.54909e-04, -1.04609e-05, 1.93724e-07, 1.3563e-08, -5.68719e-10, 0.0, 0.0),
    13: (-99.0, -3.98373e-02, 2.5584e-02, -1.40086e-02, 5.12257e-03, -1.22693e-03, 1.95284e-04, -2.08155e-05, 1.47158e-06, -6.63981e-08, 1.73653e-09, -2.00883e-11, 0.0),
    14: (-27.3399, -5.28428e-02, 1.92898e-02, -6.85113e-03, 1.66241e-03, -2.56518e-04, 2.59858e-05, -1.76428e-06, 7.98369e-08, -2.31516e-09, 3.89623e-11, -2.89518e-13, 0.0),
    15: (-18.0863, -3.37385e-02, 1.90128e-02, -5.57649e-03, 9.58115e-04, -1.04027e-04, 7.20745e-06, -3.06996e-07, 7.04597e-09, -4.00858e-11, -1.56799e-12, 2.47788e-14, 0.0),
    17: (-19.7008, -5.04194e-02, 2.49241e-02, -6.4993e-03, 1.04213e-03, -1.10278e-04, 7.91137e-06, -3.89319e-07, 1.32619e-08, -3.17232e-10, 5.41151e-12, -6.32397e-14, 3.85671e-16),
    18: (-0.990674, -6.78135e-02, 2.08936e-02, -5.30904e-03, 9.85247e-04, -1.30298e-04, 1.22503e-05, -8.17706e-07, 3.83718e-08, -1.23428e-09, 2.58477e-11, -3.16739e-13, 1.72002e-15),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 17}  # number: front surface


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
