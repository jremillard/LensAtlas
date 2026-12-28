"""US11815662B2/embodiment-1: miniature camera lens, 9 elements, 6.63 mm, f/1.79. RayOptics 0.9.12.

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
EPD = 6.63 / 1.79
HALF_FIELD = 41.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.925, 0.928, (1.545, 56.1)),  # 1
    (13.782, 0.112, None),
    (0.0, -0.04, None),  # 3: stop
    (4.882, 0.24, (1.679, 18.4)),
    (3.51, 0.566, None),  # 5
    (28.44, 0.265, (1.669, 19.5)),
    (19.125, 0.337, None),
    (-40.67, 0.947, (1.559, 40.4)),
    (-3.69, 0.07, None),
    (-4.676, 0.373, (1.614, 26)),  # 10
    (-6.829, 0.15, None),
    (-5.056, 0.256, (1.639, 23.5)),
    (-19.796, 0.078, None),
    (3.861, 0.428, (1.66, 20.4)),
    (3.399, -0.126, None),  # 15
    (0.0, 0.536, None),
    (3.247, 0.555, (1.566, 37.4)),
    (39.625, 1.279, None),
    (-9.057, 0.367, (1.566, 37.4)),
    (3.985, 0.615, None),  # 20
    (0.0, 0.26, (1.517, 64.2)),
    (0.0, 0.175, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.51018, 2.6355e-03, 2.3364e-03, -1.9485e-03, 1.153e-03, -3.8251e-04, 6.9145e-05, -5.113e-06, 0.0, 0.0),
    2: (7.2995, -1.1461e-02, 1.1581e-02, -6.871e-03, 2.942e-03, -8.5724e-04, 1.5067e-04, -1.196e-05, 0.0, 0.0),
    4: (0.47831, -2.6511e-02, 1.486e-02, -3.646e-03, -6.9617e-04, 8.5929e-04, -2.4604e-04, 2.3785e-05, 0.0, 0.0),
    5: (-0.14057, -1.9312e-02, 1.022e-02, -3.6656e-03, 1.0431e-03, -2.6944e-04, 6.5595e-05, -1.2818e-05, 0.0, 0.0),
    6: (72.367, -2.413e-02, -5.3204e-03, 4.0585e-03, -8.9532e-04, -2.4623e-04, 1.8504e-04, -2.884e-05, 0.0, 0.0),
    7: (11.912, -2.2407e-02, 1.3427e-03, -6.1658e-03, 6.9736e-03, -3.0672e-03, 6.5563e-04, -5.1655e-05, 0.0, 0.0),
    8: (89.949, -8.6864e-03, 9.3523e-03, -3.3365e-02, 4.1297e-02, -2.9104e-02, 1.2351e-02, -3.1016e-03, 4.2282e-04, -2.4006e-05),
    9: (0.79836, -1.0724e-03, 7.9773e-05, -3.5505e-03, 2.1868e-03, -6.4972e-04, 1.1243e-04, -1.1962e-05, 6.2538e-07, -7.5555e-09),
    10: (0.44598, 8.2044e-03, -1.1061e-02, 6.935e-03, -3.0201e-03, 9.4263e-04, -1.8784e-04, 2.045e-05, -9.0172e-07, -1.7929e-11),
    11: (-6.3692, -1.2526e-02, -3.1653e-03, 4.0426e-03, -2.5798e-03, 8.7989e-04, -1.6548e-04, 1.7829e-05, -1.1099e-06, 3.5064e-08),
    12: (-13.08, -3.1843e-02, 1.6853e-02, -7.7793e-03, 1.9006e-03, -2.0448e-04, 8.9069e-06, -9.1292e-07, 1.7615e-07, -9.8441e-09),
    13: (-72.356, -4.0903e-03, -1.5846e-03, -9.6308e-04, 7.127e-04, -1.6576e-04, 1.5034e-05, 2.8925e-07, -1.3413e-07, 6.0896e-09),
    14: (0.012403, -4.0091e-02, 2.562e-02, -1.3578e-02, 4.2436e-03, -8.648e-04, 1.1814e-04, -1.0711e-05, 5.8251e-07, -1.4047e-08),
    15: (-1.1489, -7.7882e-02, 4.7724e-02, -1.9784e-02, 5.0875e-03, -8.3487e-04, 8.7233e-05, -5.5978e-06, 2.0083e-07, -3.0837e-09),
    17: (-0.60691, -2.1798e-02, 3.7936e-03, -1.7655e-03, 3.3896e-04, -3.6153e-05, 2.621e-06, -1.3548e-07, 4.4117e-09, -6.4913e-11),
    18: (-13.67, 3.7483e-02, -1.3905e-02, 2.3123e-03, -2.4527e-04, 1.7885e-05, -8.6286e-07, 2.3796e-08, -2.4057e-10, -1.5639e-12),
    19: (-44.743, -2.7652e-02, 1.8354e-03, 3.9386e-04, -7.9901e-05, 6.7447e-06, -3.257e-07, 9.3852e-09, -1.5114e-10, 1.0518e-12),
    20: (-0.74047, -3.541e-02, 4.9587e-03, -4.8556e-04, 2.8593e-05, -8.3824e-07, -1.6921e-09, 9.6723e-10, -2.8357e-11, 2.7549e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 17, 9: 19}  # number: front surface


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
