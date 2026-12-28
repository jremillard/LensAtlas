"""US11391928B2/embodiment-3: telephoto lens, 6 elements, 28 mm, f/3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 28 / 3.1
HALF_FIELD = 10.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.84, None),  # 1
    (8.92, 2.717, (1.544, 56)),
    (-17.41, 0.093, None),
    (14.909, 0.877, (1.679, 18.4)),
    (10.238, 0.389, None),  # 5
    (-47.619, 0.55, (1.566, 37.4)),
    (7.406, 0.825, None),
    (-181.976, 1.447, (1.544, 56)),
    (-26.947, 0.09, None),
    (-13.176, 0.789, (1.686, 18.4)),  # 10
    (-11.894, -0.09, None),
    (0.0, 0.18, None),  # 12: stop
    (3.687, 0.853, (1.544, 56)),
    (3.679, 12.0, None),
    (0.0, 0.452, (1.517, 64.2)),  # 15
    (0.0, 6.828, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.21146, 1.5861e-04, -3.3178e-05, 3.6133e-06, -1.7079e-07, 4.2553e-09, -3.988e-11, 0.0),
    3: (-12.314, 8.2802e-04, 6.6241e-05, -1.685e-06, -2.597e-07, 2.1873e-08, -4.7572e-10, 0.0),
    4: (-2.1808, -4.3234e-03, 6.9523e-04, -7.5005e-05, 4.6478e-06, -1.4173e-07, 1.5997e-09, 0.0),
    5: (1.4484, -6.4637e-03, 1.4765e-03, -2.0277e-04, 1.5604e-05, -5.8831e-07, 8.3371e-09, 0.0),
    6: (-90.0, 9.0731e-04, 7.1517e-04, -1.0752e-04, 8.0784e-06, -2.396e-07, -1.4531e-09, 1.3182e-10),
    7: (1.1419, -9.1597e-04, 1.1252e-06, 4.7795e-07, -1.1164e-07, -1.4129e-08, 6.3638e-10, 0.0),
    8: (-90.0, 1.033e-03, -5.3629e-05, -1.0553e-06, 2.0414e-07, 1.8845e-08, -6.4735e-10, 0.0),
    9: (8.1112, 5.4197e-04, 1.2945e-04, -2.3643e-05, 3.7623e-06, -3.5068e-07, 2.142e-08, -5.4736e-10),
    10: (-90.0, 3.1005e-03, -4.7209e-04, 7.6273e-05, -7.2195e-06, 4.5516e-07, -1.3074e-08, 4.2364e-11),
    11: (-44.618, 2.5698e-03, -6.1359e-04, 1.2159e-04, -1.457e-05, 1.1248e-06, -4.5444e-08, 7.047e-10),
    13: (-4.1776, -2.2546e-03, -4.3075e-04, 9.1425e-05, -1.2087e-05, 1.0213e-06, -4.8143e-08, 9.3772e-10),
    14: (-4.0866, -2.6369e-03, -5.003e-05, 3.038e-06, 7.1577e-07, -1.0215e-07, 5.2137e-09, -1.0504e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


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
