"""US12332410B2/embodiment-1: miniature camera lens, 10 elements, 8.75 mm, f/1.95. RayOptics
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
EPD = 8.75 / 1.95
HALF_FIELD = 42.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.8931, None),  # 1: stop
    (3.115, 1.1043, (1.545, 56.1)),
    (12.222, 0.05, None),
    (13.661, 0.31, (1.686, 18.4)),
    (6.911, 0.381, None),  # 5
    (9.234, 0.345, (1.686, 18.4)),
    (9.699, 0.3156, None),
    (-54.613, 0.6117, (1.544, 56)),
    (-8.655, 0.05, None),
    (-11.352, 0.3696, (1.66, 20.4)),  # 10
    (-19.032, 0.8047, None),
    (8.102, 0.408, (1.639, 23.5)),
    (8.018, 0.5971, None),
    (-5.584, 0.5381, (1.544, 56)),
    (-5.83, 0.0932, None),  # 15
    (7.207, 0.5159, (1.587, 28.3)),
    (6.499, -1.5, None),
    (0.0, 1.5979, None),
    (6.412, 0.6477, (1.544, 56)),
    (11.019, 0.4585, None),  # 20
    (-29.606, 0.65, (1.534, 56)),
    (5.198, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.7814, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.654243, 2.745005e-03, 2.876543e-04, -6.503023e-05, 2.84189e-05, -9.22798e-06, 1.553301e-06, -2.050922e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-50.06651, 7.996204e-04, 2.487837e-03, -1.746697e-03, 5.492099e-04, -9.607282e-05, 8.138441e-06, -2.803378e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-26.40853, 2.437208e-03, 2.886838e-03, -1.227724e-03, 2.563956e-04, 5.406606e-06, -7.487761e-06, 7.175167e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (5.246476, 8.148874e-04, -1.368107e-04, 1.249843e-03, -8.457764e-04, 3.054137e-04, -5.023574e-05, 3.554977e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (3.94942, -1.424592e-02, 3.305089e-05, -2.796746e-05, -3.189205e-05, 1.056326e-04, -2.351461e-05, 1.385938e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-6.989611, -9.113524e-03, -1.17652e-03, 7.812957e-04, -3.427566e-04, 1.772907e-04, -2.668499e-05, 8.300568e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (90.0, 1.352441e-03, -6.022866e-03, 5.783986e-03, -4.304063e-03, 1.934566e-03, -5.143486e-04, 7.692023e-05, -5.040673e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (4.24979, 8.461456e-03, -8.348493e-03, 2.200222e-03, 1.349926e-03, -1.616176e-03, 7.147616e-04, -1.675303e-04, 2.09015e-05, -1.124649e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-50.22237, -3.4017e-03, -7.464916e-03, 4.711041e-03, -1.971731e-03, 6.490923e-04, -1.702803e-04, 3.394156e-05, -4.050419e-06, 1.953264e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-51.36813, -7.801241e-03, -4.212322e-03, 4.453697e-03, -2.705594e-03, 9.858859e-04, -2.09699e-04, 2.356072e-05, -9.471849e-07, -1.681967e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (2.92323, -1.953525e-02, 2.441977e-03, -1.467632e-03, 4.077871e-04, 6.870278e-06, -6.079236e-05, 2.490264e-05, -5.444759e-06, 7.180998e-07, -5.413665e-08, 1.811195e-09, 0.0, 0.0, 0.0),
    13: (1.565122, -1.861571e-02, 2.937071e-03, -1.923504e-03, 6.765068e-04, -1.381942e-04, 1.467389e-05, -4.382457e-07, -5.089941e-08, 4.60615e-09, -1.071677e-10, 0.0, 0.0, 0.0, 0.0),
    14: (0.4840572, 1.608729e-02, -7.013273e-03, 1.364095e-03, -7.49174e-04, 3.617866e-04, -8.77355e-05, 1.177163e-05, -9.057128e-07, 3.766214e-08, -6.580461e-10, 0.0, 0.0, 0.0, 0.0),
    15: (0.2891532, -9.934399e-04, 5.832967e-03, -5.060206e-03, 1.705642e-03, -3.075674e-04, 3.320275e-05, -2.2036e-06, 8.690138e-08, -1.814972e-09, 1.448999e-11, 0.0, 0.0, 0.0, 0.0),
    16: (-13.77454, -2.427419e-02, 8.176369e-03, -3.456098e-03, 1.108166e-03, -2.793622e-04, 4.943889e-05, -5.755709e-06, 4.289321e-07, -1.967306e-08, 5.056467e-10, -5.575294e-12, 0.0, 0.0, 0.0),
    17: (-14.60072, -1.008471e-02, -8.370334e-03, 5.260767e-03, -1.533216e-03, 2.633079e-04, -2.879433e-05, 2.064807e-06, -9.680792e-08, 2.855941e-09, -4.799648e-11, 3.489991e-13, 0.0, 0.0, 0.0),
    19: (-1.142581, -1.634838e-02, -6.171353e-03, 2.583856e-03, -4.446112e-04, 4.203751e-05, -2.168534e-06, 3.998118e-08, 1.958392e-09, -1.52297e-10, 4.4742e-12, -6.52174e-14, 3.901859e-16, 0.0, 0.0),
    20: (0.8536253, -1.841078e-02, 2.143035e-03, -9.173041e-04, 3.399267e-04, -6.651724e-05, 7.70537e-06, -5.70407e-07, 2.790944e-08, -9.040618e-10, 1.877607e-11, -2.293849e-13, 1.317641e-15, -1.171438e-18, 0.0),
    21: (0.0, -4.00584e-02, 7.159282e-03, -1.931532e-04, -1.061078e-04, 1.887984e-05, -1.674792e-06, 9.431214e-08, -3.608484e-09, 9.554125e-11, -1.730758e-12, 2.053208e-14, -1.440092e-16, 4.534852e-19, -1.529311e-24),
    22: (-1.002451, -3.649476e-02, 7.675893e-03, -1.090354e-03, 1.07209e-04, -7.688316e-06, 4.190318e-07, -1.77949e-08, 5.884303e-10, -1.473202e-11, 2.658231e-13, -3.218889e-15, 2.321577e-17, -7.506803e-20, 8.670393e-25),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 16,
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
