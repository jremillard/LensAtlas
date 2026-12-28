"""US12025777B2/embodiment-5: miniature camera lens, 8 elements, 4.64 mm, f/1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.64 / 1.72
HALF_FIELD = 42.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-134.099, 0.353, (1.545, 56.1)),  # 1
    (17.604, 0.274, None),
    (2.434, 0.78, (1.545, 56.1)),
    (-28.176, -0.05, None),
    (0.0, 0.166, None),  # 5: stop
    (3.542, 0.25, (1.669, 19.5)),
    (2.187, 0.396, None),
    (5.551, 0.325, (1.639, 23.5)),
    (5.802, 0.08, None),
    (25.243, 0.641, (1.544, 56)),  # 10
    (-7.616, 0.47, None),
    (-23.407, 0.382, (1.562, 44.6)),
    (9.681, 0.073, None),
    (1.734, 0.416, (1.544, 56)),
    (2.925, 0.4, None),  # 15
    (0.0, 0.3, None),
    (3.085, 0.52, (1.534, 56)),
    (1.513, 0.478, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.288, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0, -1.2563e-02, 8.6033e-03, -1.8612e-03, 1.4266e-04, 2.2376e-05, -4.6896e-06, 1.7402e-07, 0.0, 0.0),
    2: (-80.0, -2.1499e-02, 2.1303e-02, -7.6131e-03, 1.9785e-03, -3.4308e-04, 4.2151e-05, -1.9954e-06, 0.0, 0.0),
    3: (-0.14116, -1.6165e-02, 1.6392e-02, -1.3472e-02, 8.0775e-03, -2.8471e-03, 4.1953e-04, 0.0, 0.0, 0.0),
    4: (-12.849, -1.7279e-02, 2.7412e-02, -3.344e-02, 2.713e-02, -1.4559e-02, 4.5005e-03, -5.8861e-04, 0.0, 0.0),
    6: (-27.046, 1.1393e-03, 3.0262e-03, -5.6434e-04, -1.7625e-03, 6.0556e-04, 4.0242e-07, 0.0, 0.0, 0.0),
    7: (-5.6393, -6.0252e-03, 2.8516e-02, -2.0269e-02, 1.0427e-02, -3.7516e-03, 8.024e-04, -6.2627e-05, 0.0, 0.0),
    8: (-8.7128, -1.6737e-02, -2.3001e-02, 3.177e-02, -2.4073e-02, 9.7769e-03, -1.5309e-03, 0.0, 0.0, 0.0),
    9: (-1.9631, 3.4897e-02, -1.1334e-01, 1.167e-01, -6.9228e-02, 2.0869e-02, -2.385e-03, 0.0, 0.0, 0.0),
    10: (50.0, 7.7646e-02, -1.2267e-01, 1.1211e-01, -5.8304e-02, 1.5258e-02, -1.5367e-03, 0.0, 0.0, 0.0),
    11: (-72.123, 1.3747e-02, -3.8321e-02, 2.6244e-02, -1.122e-02, 4.0578e-03, -1.1417e-03, 1.4034e-04, 0.0, 0.0),
    12: (-16.969, 8.1722e-02, -8.7249e-02, 5.4743e-02, -2.6868e-02, 7.9065e-03, -1.1901e-03, 6.3374e-05, 0.0, 0.0),
    13: (-1.0, -7.6003e-02, 4.9531e-02, -2.9875e-02, 1.1151e-02, -3.2959e-03, 7.7039e-04, -1.0537e-04, 5.7904e-06, 0.0),
    14: (-5.6287, 4.5436e-03, -9.6568e-03, -9.9802e-03, 7.3033e-03, -2.5475e-03, 5.1159e-04, -5.3352e-05, 2.2081e-06, 0.0),
    15: (-0.29749, 4.2222e-02, -5.2099e-02, 1.8626e-02, -3.8708e-03, 5.0965e-04, -4.202e-05, 1.9665e-06, -3.9532e-08, 0.0),
    17: (-7.9694, -1.2495e-01, 3.2641e-02, -2.3636e-03, -3.5756e-04, 8.9582e-05, -7.9081e-06, 3.3283e-07, -5.5746e-09, 0.0),
    18: (-3.7566, -8.3268e-02, 3.0599e-02, -8.4427e-03, 1.7365e-03, -2.6439e-04, 2.7598e-05, -1.7937e-06, 6.433e-08, -9.672e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 17}  # number: front surface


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
