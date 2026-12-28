"""US10795125B2/embodiment-3: miniature camera lens, 7 elements, 4.075 mm, f/1.78. RayOptics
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
EPD = 4.075 / 1.78
HALF_FIELD = 40.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.313, None),  # 1: stop
    (0.0, -0.313, None),
    (2.12612386, 0.56, (1.5441, 56.12)),
    (5.905562125, 0.049, None),
    (3.712845683, 0.375, (1.651, 21.51)),  # 5
    (3.031483696, 0.503, None),
    (-4.811760773, 0.209, (1.9717, 22.41)),
    (-7.318293895, 0.032, None),
    (7.952852518, 0.45, (1.5441, 56.12)),
    (112.5014659, 0.516, None),  # 10
    (-35.4970163, 0.872, (1.5441, 56.12)),
    (-1.092327428, 0.031, None),
    (-6.009885754, 0.306, (1.7029, 24.96)),
    (-8.968844522, 0.289, None),
    (-11.41802769, 0.315, (1.5352, 56.12)),  # 15
    (1.228895833, 0.6, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.408, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.07241, 1.1098e-02, 5.8804e-03, -1.6977e-03, 1.3871e-03, 1.6383e-03, 3.7486e-04, -9.3476e-04),
    4: (-100.01, -6.821e-03, 4.4454e-04, 4.411e-03, -9.8793e-04, -3.9316e-03, -6.7257e-04, 1.3337e-03),
    5: (-23.342, -2.6987e-02, -6.0687e-03, 3.3532e-03, -3.4159e-03, 1.2656e-03, -8.8633e-05, 1.071e-03),
    6: (-4.6312, -8.0948e-03, -1.4187e-02, -2.3722e-04, -2.2648e-04, 8.8695e-04, 7.1099e-05, 3.8669e-03),
    7: (16.304, -5.4557e-03, -4.1045e-02, -2.2298e-02, 3.0002e-03, 6.6681e-03, -3.1675e-03, 3.6121e-03),
    8: (23.12, -7.6621e-03, -3.5667e-02, -5.0221e-03, 5.5907e-03, 3.9369e-03, 5.1635e-04, -2.0293e-03),
    9: (6.5015, -6.224e-02, 1.0626e-02, 2.9927e-03, -5.4372e-04, -2.1852e-04, 6.45e-05, -7.5999e-05),
    10: (-80.947, -6.2611e-02, 2.8017e-03, -1.6978e-04, -1.0253e-03, -2.3973e-04, 1.654e-04, 1.3785e-04),
    11: (-64.548, -2.9333e-02, 2.0095e-03, 1.8947e-03, -1.2232e-03, -1.3892e-04, 3.1543e-05, 9.2974e-06),
    12: (-3.639, -5.5713e-02, 1.8695e-02, -2.9665e-04, -2.0648e-04, -4.6353e-05, 2.908e-06, -2.8979e-06),
    13: (2.0982, -1.2487e-02, 2.0525e-04, 1.2192e-04, 1.087e-05, 2.5726e-06, 6.1662e-07, -3.7269e-08),
    14: (-25.974, -1.0825e-02, 1.9591e-04, 3.8673e-05, 4.156e-06, -7.3989e-07, -7.7333e-09, 7.6112e-08),
    15: (6.6524, -9.1342e-03, 2.318e-03, 2.1623e-05, -1.297e-05, -6.8925e-07, 5.9533e-09, 4.3797e-09),
    16: (-6.4996, -2.0015e-02, 3.6956e-03, -4.6941e-04, 2.0541e-05, 8.51e-07, -7.8372e-09, -6.6831e-09),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
