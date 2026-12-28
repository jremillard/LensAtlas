"""US12099256B2/table-1: wide-angle lens, 7 elements, 3.565 mm, f/1.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 446.049
STOP = 1
EPD = 3.565 / 1.98
HALF_FIELD = 45.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.197, None),  # 1: stop
    (1.881, 0.432, (1.539, 52.86)),
    (6.727, 0.147, None),
    (-22.902, 0.352, (1.535, 55.79)),
    (-4.125, 0.124, None),  # 5
    (-4.423, 0.22, (1.659, 21.22)),
    (-9.227, 0.17, None),
    (-17.297, 0.352, (1.671, 20.39)),
    (19.183, 0.212, None),
    (-5.003, 0.75, (1.578, 34.3)),  # 10
    (-1.246, 0.095, None),
    (-5.855, 0.306, (1.671, 20.39)),
    (9.896, 0.348, None),
    (1.215, 0.408, (1.563, 39.24)),
    (0.804, 0.506, None),  # 15
    (0.0, 0.234, (1.517, 64.167)),
    (0.0, 0.386, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.54635, -1.0873e-03, -7.2443e-02, 8.2285e-01, -5.0089e+00, 1.6575e+01, -3.2371e+01, 3.7028e+01, -2.2985e+01, 5.9809e+00),
    3: (21.177, -2.6947e-02, -2.5124e-01, 1.9177e+00, -9.5428e+00, 2.8894e+01, -5.427e+01, 6.1446e+01, -3.8285e+01, 1.008e+01),
    4: (99.0, -4.3175e-02, -3.3378e-02, 1.1413e-01, -1.9767e-01, 1.7213e-01, -1.5959e-02, -1.3668e-02, 0.0, 0.0),
    5: (3.8413, -5.5636e-02, -1.7834e-02, 1.1703e-01, -3.35e-01, 5.3756e-01, -4.5899e-01, 1.566e-01, 0.0, 0.0),
    6: (0.67267, -1.546e-02, 2.7862e-01, -2.2147e+00, 9.9082e+00, -2.7255e+01, 4.7116e+01, -4.9938e+01, 2.9623e+01, -7.5178e+00),
    7: (-2.954, 1.1055e-02, -6.9698e-02, 3.5719e-01, -1.4683e+00, 3.8535e+00, -5.9581e+00, 5.2251e+00, -2.3906e+00, 4.4046e-01),
    8: (99.0, -1.3355e-01, -2.1894e-02, -2.4512e-01, 1.4509e+00, -4.8166e+00, 9.3781e+00, -1.0482e+01, 6.2011e+00, -1.5008e+00),
    9: (-72.615, -1.0099e-01, -1.6942e-02, 3.641e-01, -1.0168e+00, 1.4948e+00, -1.3117e+00, 6.8851e-01, -2.008e-01, 2.5506e-02),
    10: (8.9781, -1.1043e-01, -6.9817e-02, 9.6642e-01, -2.1536e+00, 2.6075e+00, -1.9606e+00, 9.176e-01, -2.4743e-01, 2.9682e-02),
    11: (-2.8204, -1.3372e-01, 2.5462e-01, -4.3073e-01, 5.5136e-01, -5.0263e-01, 3.0465e-01, -1.1405e-01, 2.3526e-02, -2.0138e-03),
    12: (-99.0, 1.905e-01, -8.9014e-02, -6.3446e-02, 9.9996e-02, -6.3673e-02, 2.3915e-02, -5.4132e-03, 6.7975e-04, -3.6269e-05),
    13: (13.007, 1.9848e-01, -1.8922e-01, 9.1394e-02, -2.9585e-02, 6.3377e-03, -8.2164e-04, 5.2914e-05, -4.8057e-07, -7.9295e-08),
    14: (-7.6415, -2.2474e-02, -1.1306e-01, 1.0154e-01, -4.8364e-02, 1.4261e-02, -2.6125e-03, 2.8784e-04, -1.7448e-05, 4.471e-07),
    15: (-3.562, -6.5706e-02, -8.1754e-03, 2.0629e-02, -1.1205e-02, 3.2745e-03, -5.6374e-04, 5.6834e-05, -3.0959e-06, 7.0228e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
