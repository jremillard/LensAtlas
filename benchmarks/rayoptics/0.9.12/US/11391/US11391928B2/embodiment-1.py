"""US11391928B2/embodiment-1: telephoto lens, 6 elements, 28 mm, f/3. RayOptics 0.9.12.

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
EPD = 28 / 3
HALF_FIELD = 10.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.788, None),  # 1: stop
    (7.384, 2.77, (1.544, 56)),
    (43.943, 1.26, None),
    (13.119, 1.18, (1.679, 18.4)),
    (5.731, 0.536, None),  # 5
    (12.116, 0.55, (1.544, 56)),
    (8.571, 0.437, None),
    (12.931, 2.4, (1.544, 56)),
    (35.658, 0.507, None),
    (28.33, 0.933, (1.686, 18.4)),  # 10
    (-79.199, 0.352, None),
    (4.904, 0.652, (1.544, 56)),
    (3.874, 12.0, None),
    (0.0, 0.452, (1.517, 64.2)),
    (0.0, 2.528, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1667, 1.1053e-04, -1.0972e-05, 2.3642e-06, -1.6579e-07, 5.5808e-09, -6.8205e-11, 0.0),
    3: (48.066, 1.8815e-04, 6.7186e-05, -1.4423e-06, -2.87e-07, 2.1608e-08, -4.3755e-10, 0.0),
    4: (-0.80197, -4.0939e-03, 7.0418e-04, -7.4668e-05, 4.6082e-06, -1.4426e-07, 1.7519e-09, 0.0),
    5: (-0.057546, -7.2295e-03, 1.4902e-03, -2.0328e-04, 1.5622e-05, -5.8566e-07, 8.3385e-09, 0.0),
    6: (0.79152, -1.1003e-03, 6.8266e-04, -1.0768e-04, 8.1205e-06, -2.3953e-07, -1.5293e-09, 1.4608e-10),
    7: (0.92372, -4.2017e-05, -1.4908e-05, 1.5668e-06, 5.3741e-08, -6.2742e-09, -4.1941e-11, 0.0),
    8: (2.4485, 1.762e-04, 3.393e-05, 9.1187e-08, 2.9928e-08, 7.289e-09, -4.1307e-10, 0.0),
    9: (50.0, 2.0762e-03, 2.9698e-06, -1.9543e-05, 3.9704e-06, -3.8352e-07, 1.9478e-08, -4.129e-10),
    10: (20.106, 1.9539e-03, -4.8721e-04, 6.8228e-05, -7.4196e-06, 4.7033e-07, -1.2257e-08, 4.8778e-11),
    11: (-90.0, 2.3151e-03, -7.1231e-04, 1.2002e-04, -1.4928e-05, 1.13e-06, -4.3822e-08, 6.7306e-10),
    12: (-6.0373, -6.5626e-04, -5.414e-04, 9.2519e-05, -1.1883e-05, 1.0108e-06, -4.6695e-08, 8.6656e-10),
    13: (-3.951, -2.293e-03, -1.6681e-05, -5.9931e-06, 1.2851e-06, -7.1964e-08, 7.3681e-10, 2.7203e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
