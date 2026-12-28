"""US9442275B2/embodiment-3: miniature camera lens, 6 elements, 4.567 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 4.567 / 1.8
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.40716, None),  # 1: stop
    (2.27307, 0.394773, (1.565, 58)),
    (4.65508, 0.136967, None),
    (3.59593, 0.453114, (1.514, 56.8)),
    (5.6749, 0.397828, None),  # 5
    (-5.77552, 0.200007, (1.65, 21.4)),
    (-18.0473, 0.119083, None),
    (5.72257, 0.328248, (1.53, 55.8)),
    (8.57553, 0.243133, None),
    (-10.1296, 1.316284, (1.565, 58)),  # 10
    (-1.90329, 1.082655, None),
    (-3.38047, 0.485365, (1.54, 49.7)),
    (3.41628, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.231045, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.688613, -1.09361e-02, 3.49234e-03, -2.83966e-03, 1.98391e-03, 0.0, 0.0),
    3: (-19.915022, 9.83843e-03, 6.28308e-03, 3.53996e-03, 5.67911e-04, 0.0, 0.0),
    4: (-13.44476, 2.20904e-02, 5.32584e-03, 5.2828e-03, -9.47909e-04, 0.0, 0.0),
    5: (7.106845, -1.48147e-02, -9.06469e-04, -2.70656e-03, -8.02943e-05, 0.0, 0.0),
    6: (-40.457117, -2.83855e-02, 1.22031e-03, -4.70092e-03, 5.65341e-04, 0.0, 0.0),
    7: (1.183058, -4.69319e-03, 1.17297e-02, 3.56253e-03, -2.70168e-04, 0.0, 0.0),
    8: (-49.998983, -4.68223e-02, -1.2752e-02, 1.53523e-02, -3.14722e-03, 0.0, 0.0),
    9: (-49.998565, -3.67367e-02, -2.41578e-02, 3.23851e-04, 3.45202e-03, 0.0, 0.0),
    10: (-9.182223, -1.57972e-02, -4.89652e-03, -1.19851e-02, -7.66093e-04, 4.39237e-03, -8.88106e-04),
    11: (-2.455477, -1.9363e-02, -1.75618e-03, -4.9876e-04, 5.81798e-05, 2.77543e-05, 8.31965e-07),
    12: (-8.067073, -5.69836e-02, 4.56807e-03, 5.69979e-04, -5.99545e-05, -1.99383e-05, 1.16609e-06),
    13: (-15.880321, -1.71781e-02, 1.15717e-03, -5.45157e-05, -2.63177e-06, 7.42974e-08, -2.69447e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
