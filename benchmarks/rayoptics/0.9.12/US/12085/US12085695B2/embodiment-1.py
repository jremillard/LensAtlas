"""US12085695B2/embodiment-1: miniature camera lens, 10 elements, 8.64 mm, f/1.95. RayOptics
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
EPD = 8.64 / 1.95
HALF_FIELD = 43.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.67, None),  # 1: stop
    (3.466002, 0.5879, (1.545, 56.1)),
    (5.043343, 0.0559, None),
    (5.017566, 0.7366, (1.544, 56)),
    (10.479355, 0.06, None),  # 5
    (10.097068, 0.3024, (1.686, 18.4)),
    (6.428232, 0.215, None),
    (7.059028, 0.4825, (1.544, 56)),
    (15.087904, 0.2018, None),
    (0.0, 0.3793, None),  # 10
    (-22.054638, 0.5446, (1.544, 56)),
    (-8.97986, 0.0615, None),
    (-10.542175, 0.3675, (1.686, 18.4)),
    (-27.399761, 0.6167, None),
    (11.029896, 0.467, (1.66, 20.4)),  # 15
    (11.055458, 0.6697, None),
    (8.458339, 0.6919, (1.686, 18.4)),
    (7.723823, 0.0735, None),
    (6.591231, 0.6732, (1.566, 37.4)),
    (9.958717, 0.9469, None),  # 20
    (-15.471361, 0.7704, (1.566, 37.4)),
    (6.389913, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.3746, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-1.324417, 2.123677e-03, 9.533603e-04, -8.909202e-04, 3.260005e-04, -5.619764e-05, 2.910519e-06, 1.9116e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-2.1933, -5.451777e-03, 1.382403e-02, -1.231155e-02, 5.562563e-03, -1.238637e-03, 1.257681e-04, -4.531204e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.798617, -5.159817e-03, 1.434509e-02, -1.319559e-02, 6.166269e-03, -1.468452e-03, 1.693223e-04, -7.498732e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-99.0, -7.412586e-03, 2.110907e-02, -2.186848e-02, 1.066224e-02, -2.787105e-03, 3.790111e-04, -2.091148e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-74.02534, -1.100296e-02, 2.554992e-02, -2.208182e-02, 1.040712e-02, -2.651322e-03, 3.513973e-04, -1.910003e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.035416, -1.231474e-02, 1.258981e-02, -7.724427e-03, 3.20012e-03, -6.758232e-04, 7.333921e-05, -3.448948e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (7.453347, -1.344021e-02, 3.196982e-03, -2.525639e-03, 9.169309e-04, -8.115178e-05, -6.466008e-06, 1.165106e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (5.140991, -2.070783e-03, -8.655884e-04, 4.731792e-04, -4.045585e-04, 2.228406e-04, -5.015298e-05, 3.951906e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (86.5983, -7.279507e-03, 1.865925e-03, -1.451315e-03, 6.21516e-04, -2.406186e-04, 7.106924e-05, -1.312091e-05, 8.775616e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (11.89594, 5.199487e-03, -3.033007e-02, 4.34422e-02, -3.457801e-02, 1.662229e-02, -4.963361e-03, 9.021294e-04, -9.16295e-05, 3.998799e-06, 0.0, 0.0, 0.0, 0.0),
    13: (1.921919, 8.942364e-03, -3.504909e-02, 4.111695e-02, -2.950996e-02, 1.313177e-02, -3.650098e-03, 6.150486e-04, -5.714453e-05, 2.232669e-06, 0.0, 0.0, 0.0, 0.0),
    14: (81.72279, 2.818995e-03, -1.366803e-02, 1.077967e-02, -5.91402e-03, 2.124037e-03, -4.881893e-04, 6.86545e-05, -5.316932e-06, 1.722091e-07, 0.0, 0.0, 0.0, 0.0),
    15: (7.098194, -2.085657e-02, 1.220267e-02, -8.78187e-03, 3.672888e-03, -9.183846e-04, 1.170195e-04, -1.806029e-06, -1.475188e-06, 1.755565e-07, -6.452761e-09, 0.0, 0.0, 0.0),
    16: (4.010414, -3.036517e-02, 1.471726e-02, -8.586877e-03, 3.383187e-03, -8.912507e-04, 1.539336e-04, -1.715084e-05, 1.192529e-06, -4.726072e-08, 8.16901e-10, 0.0, 0.0, 0.0),
    17: (-18.56142, -1.173629e-02, -1.453079e-03, 1.985966e-03, -1.586632e-03, 6.669013e-04, -1.700897e-04, 2.763053e-05, -2.856054e-06, 1.809531e-07, -6.382013e-09, 9.565793e-11, 0.0, 0.0),
    18: (-30.38765, -2.167463e-02, 9.998236e-03, -4.760894e-03, 1.374503e-03, -2.557189e-04, 3.175893e-05, -2.655009e-06, 1.473808e-07, -5.207151e-09, 1.061024e-10, -9.512797e-13, 0.0, 0.0),
    19: (-1.587371, -4.234399e-02, 1.114594e-02, -2.682085e-03, 5.706806e-04, -9.670959e-05, 1.158133e-05, -9.365296e-07, 5.052198e-08, -1.789036e-09, 3.988632e-11, -5.071292e-13, 2.799198e-15, 0.0),
    20: (-0.6049788, -1.83341e-02, -6.352804e-04, 1.730666e-03, -5.075066e-04, 8.174915e-05, -8.660303e-06, 6.408108e-07, -3.378467e-08, 1.265253e-09, -3.286152e-11, 5.614409e-13, -5.655389e-15, 2.533824e-17),
    21: (2.387568, -3.07238e-02, 4.770642e-03, -2.072364e-04, -1.776184e-05, 2.671121e-06, -1.339899e-07, 2.020728e-09, 1.090339e-10, -7.20648e-12, 2.001589e-13, -3.129156e-15, 2.693503e-17, -1.000265e-19),
    22: (-1.087728, -3.048168e-02, 6.199514e-03, -1.000633e-03, 1.243113e-04, -1.172427e-05, 8.209597e-07, -4.198709e-08, 1.549904e-09, -4.065676e-11, 7.371447e-13, -8.766563e-15, 6.145455e-17, -1.923024e-19),
}  # fmt: skip

ELEMENTS = {
    1: 2,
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
