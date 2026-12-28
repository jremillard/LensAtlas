"""US12085695B2/embodiment-6: miniature camera lens, 10 elements, 7.31 mm, f/1.75. RayOptics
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
STOP = 3
EPD = 7.31 / 1.75
HALF_FIELD = 41.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.76795, 0.28, (1.545, 56)),  # 1
    (6.323841, 0.6, None),
    (0.0, -0.55, None),  # 3: stop
    (4.121187, 0.799, (1.545, 56)),
    (64.890469, 0.08, None),  # 5
    (60.506688, 0.28, (1.68, 18.2)),
    (11.831995, 0.331, None),
    (6.778348, 0.528, (1.544, 56)),
    (13.770213, -0.235, None),
    (0.0, 0.705, None),  # 10
    (-6.317631, 0.28, (1.566, 37.4)),
    (-5.500523, 0.399, None),
    (-37.711639, 0.536, (1.66, 20.4)),
    (-37.317401, 0.1, None),
    (-64.00504, 0.249, (1.566, 37.4)),  # 15
    (17.670324, 0.278, None),
    (-9.947466, 0.986, (1.544, 56)),
    (-2.580451, 0.291, None),
    (37.441, 0.802, (1.68, 18.2)),
    (8.581523, 0.88, None),  # 20
    (11.182842, 0.88, (1.535, 56.3)),
    (2.719358, 0.8, None),
    (0.0, 0.42, (1.517, 64.2)),
    (0.0, 0.2825, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (-0.2517664, -7.010205e-03, 1.604882e-03, 2.716907e-05, -9.284328e-05, 1.376468e-05, -6.579872e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.060441, -1.820251e-02, 9.759619e-03, -2.228366e-03, 2.792969e-04, -2.816893e-05, 2.239665e-06, -9.616101e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.671374, -1.369569e-02, 6.509833e-03, -1.874901e-03, 2.965394e-04, -2.283211e-05, -6.303287e-07, 1.707452e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (47.71147, 2.707437e-02, -3.655199e-02, 2.152652e-02, -7.281867e-03, 1.480178e-03, -1.694519e-04, 8.553991e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-50.19401, 2.783034e-02, -4.354294e-02, 2.779496e-02, -9.900492e-03, 2.057666e-03, -2.341595e-04, 1.14125e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-53.66241, 6.766004e-03, -1.93725e-02, 1.416734e-02, -5.493263e-03, 1.225804e-03, -1.46965e-04, 7.489476e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-43.79441, 4.100946e-03, -9.906663e-03, 3.915136e-03, -1.030401e-03, 1.620641e-04, -1.287746e-05, 2.994813e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-87.69689, -4.784157e-03, -4.815519e-03, 1.051153e-03, -2.691329e-04, 4.095641e-05, -2.314618e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (2.878145, 4.682197e-04, -4.599876e-03, 1.609094e-03, -3.119914e-04, 2.263162e-05, 2.993168e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (1.290574, 1.763525e-03, -4.360653e-03, 2.191052e-03, -4.202247e-04, 2.562866e-05, -1.87173e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (90.0, -1.271542e-02, -3.315008e-03, 1.548762e-03, -4.081181e-04, 7.548849e-05, -1.156512e-05, 8.397927e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (90.0, 8.740802e-04, -6.362868e-03, 1.905174e-03, -3.182404e-04, 2.545367e-05, -6.831278e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (90.0, 5.149135e-03, -7.974674e-03, 2.774885e-03, -5.322931e-04, 4.979348e-05, -1.896882e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (38.87985, -6.471106e-03, -2.679032e-03, 5.744834e-04, -8.106137e-05, 5.379203e-06, -1.740998e-07, -2.036109e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (10.6547, 5.271729e-03, 1.241537e-03, -1.597713e-03, 3.611137e-04, -3.922637e-05, 2.537692e-06, -8.340226e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    18: (-1.130232, 2.888106e-02, -1.695002e-02, 7.378338e-03, -2.51545e-03, 6.2065e-04, -1.074635e-04, 1.264063e-05, -9.470398e-07, 4.020389e-08, -7.297441e-10, 0.0, 0.0),
    19: (85.75521, 2.525582e-02, -1.80887e-02, 7.844299e-03, -3.113924e-03, 1.008795e-03, -2.436463e-04, 4.171017e-05, -4.861819e-06, 3.642551e-07, -1.573469e-08, 2.967202e-10, 0.0),
    20: (-64.63571, 1.513213e-02, -6.720477e-03, 1.312209e-03, -1.99604e-04, 2.653681e-05, -2.842159e-06, 2.135794e-07, -1.011215e-08, 2.672688e-10, -2.990971e-12, 0.0, 0.0),
    21: (-1.760138, -4.123215e-02, 9.185213e-03, -1.963153e-03, 2.779036e-04, -2.12119e-05, 5.775909e-07, 3.508959e-08, -3.838345e-09, 1.526231e-10, -2.970366e-12, 2.349642e-14, 0.0),
    22: (-4.48106, -2.523269e-02, 5.775759e-03, -9.624244e-04, 9.748498e-05, -4.504762e-06, -1.522538e-07, 3.666695e-08, -2.521769e-09, 9.61195e-11, -2.164222e-12, 2.699928e-14, -1.443049e-16),
}  # fmt: skip

ELEMENTS = {
    1: 1,
    2: 4,
    3: 6,
    4: 8,
    5: 11,
    6: 13,
    7: 15,
    8: 17,
    9: 19,
    10: 21,
}  # number: front surface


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
