"""US11391928B2/embodiment-2: telephoto lens, 6 elements, 28 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 28 / 3
HALF_FIELD = 10.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.584, 2.478, (1.544, 56)),  # 1
    (189.947, 0.796, None),
    (7.738, 0.841, (1.679, 18.4)),
    (4.944, 0.512, None),
    (10.378, 0.771, (1.544, 56)),  # 5
    (8.697, 0.882, None),
    (0.0, -0.3, None),  # 7: stop
    (60.581, 2.4, (1.544, 56)),
    (-24.833, 0.138, None),
    (-40.502, 1.311, (1.686, 18.4)),  # 10
    (-22.745, 0.346, None),
    (4.749, 1.078, (1.544, 56)),
    (3.688, 12.0, None),
    (0.0, 0.452, (1.517, 64.2)),
    (0.0, 4.294, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.24268, 1.556e-04, -9.5624e-06, 2.4171e-06, -1.621e-07, 5.323e-09, -6.5096e-11, 0.0),
    2: (50.0, 7.0102e-04, 7.1469e-05, -1.2954e-06, -2.8834e-07, 2.1576e-08, -4.2e-10, 0.0),
    3: (-1.0415, -4.1095e-03, 6.9688e-04, -7.5423e-05, 4.6293e-06, -1.4174e-07, 1.6618e-09, 0.0),
    4: (-0.10294, -7.0986e-03, 1.4425e-03, -2.0313e-04, 1.5617e-05, -5.8811e-07, 8.358e-09, 0.0),
    5: (2.4791, -8.18e-04, 7.1659e-04, -1.0792e-04, 8.0672e-06, -2.41e-07, -1.5982e-09, 1.323e-10),
    6: (1.1976, -1.569e-05, -2.5322e-05, 7.4594e-07, -6.0133e-08, -1.4378e-08, 3.9407e-10, 0.0),
    8: (50.0, 5.194e-04, 5.3868e-06, -1.0579e-06, 7.1991e-08, 1.421e-08, -3.9526e-10, 0.0),
    9: (30.437, 9.3337e-04, 1.0678e-04, -2.2043e-05, 3.8681e-06, -3.5268e-07, 2.1019e-08, -5.2918e-10),
    10: (-90.0, 2.8393e-03, -4.9184e-04, 7.3164e-05, -7.3857e-06, 4.5554e-07, -1.2535e-08, 6.804e-11),
    11: (-0.42244, 2.4255e-03, -6.4165e-04, 1.1989e-04, -1.4833e-05, 1.1153e-06, -4.47e-08, 7.4293e-10),
    12: (-4.7037, -2.0162e-03, -4.272e-04, 9.067e-05, -1.2023e-05, 1.0245e-06, -4.71e-08, 8.8737e-10),
    13: (-3.4033, -2.1709e-03, -3.1896e-05, -2.1343e-07, 1.1173e-06, -8.8657e-08, 1.9993e-09, 8.3925e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
