"""US10288846B1/embodiment-2: miniature camera lens, 7 elements, 3.879 mm, f/2.18. RayOptics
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
EPD = 3.879 / 2.18
HALF_FIELD = 37.395

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.287, 0.21, (1.6509, 21.52)),
    (1.029, 0.105, None),
    (1.697, 0.615, (1.5352, 56.09)),
    (9.716, 0.212, None),  # 5
    (4.93, 0.372, (1.8014, 45.45)),
    (12.061, 0.359, None),
    (-4.343, 0.685, (1.6355, 23.97)),
    (-21.151, 0.354, None),
    (-3.922, 0.552, (1.729, 54.04)),  # 10
    (-1.205, 0.03, None),
    (7.27, 0.332, (1.5352, 56.09)),
    (2.996, 0.05, None),
    (1.921, 0.26, (1.6509, 21.52)),
    (0.946, 0.654, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.9626, -2.998e-02, -5.8305e-03, -9.7413e-03, -4.8358e-02, 5.0941e-02, -1.7228e-02, -4.3179e-03),
    3: (-2.2913, 1.4776e-02, -6.0685e-02, -4.1612e-04, 1.7588e-03, -2.7686e-02, 5.0855e-03, 4.5978e-03),
    4: (-1.053, -3.325e-02, 6.4227e-03, 3.9312e-02, -1.2573e-02, 7.3831e-03, 2.1472e-03, -1.8236e-03),
    5: (-119.6, -7.2735e-02, 3.513e-02, 1.2856e-02, 6.0555e-02, -1.2724e-02, 6.8151e-03, 6.2686e-03),
    6: (-17.39, -6.2981e-02, -1.5216e-02, 4.1939e-02, 7.2405e-03, -9.4723e-03, -2.9948e-03, -2.4337e-03),
    7: (-151.18, -6.7297e-02, -2.1613e-02, 6.9081e-03, 6.3795e-03, 3.2399e-03, -1.0135e-02, 2.5328e-03),
    8: (10.575, -1.012e-01, -1.3351e-02, 6.2454e-03, -3.6946e-03, -6.0721e-03, 5.4767e-03, 4.385e-03),
    9: (-5.3412, -7.2053e-02, 2.7367e-02, -1.0718e-02, 2.0511e-03, 5.0501e-04, -5.4906e-04, 1.8901e-04),
    10: (2.645, -3.3001e-04, 1.9761e-02, -4.5184e-03, -2.0883e-07, -3.2996e-04, 1.486e-06, 3.7458e-05),
    11: (-4.8705, -5.8566e-02, 3.7366e-02, -4.322e-03, -5.1469e-04, -4.7663e-05, 1.5409e-05, 1.0544e-05),
    12: (0.0, -2.5409e-02, 1.5026e-03, 3.9021e-04, 1.9774e-05, -9.1806e-06, -4.9126e-07, 1.244e-07),
    13: (-4.0028, -1.657e-02, -2.3016e-03, 5.9524e-04, -7.4472e-05, -8.6964e-07, 5.4862e-07, 2.2469e-08),
    14: (-5.1184, -3.5952e-02, 3.3052e-03, -2.8615e-04, 1.9365e-05, 9.365e-06, 3.5633e-06, -8.606e-07),
    15: (-4.6865, -3.5073e-02, 3.8208e-03, 1.2018e-05, -1.3182e-05, -3.7022e-06, 4.6118e-07, -1.5207e-08),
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
