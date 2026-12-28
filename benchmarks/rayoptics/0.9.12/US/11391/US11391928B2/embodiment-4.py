"""US11391928B2/embodiment-4: telephoto lens, 6 elements, 28 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 28 / 3.2
HALF_FIELD = 10.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.672, 2.386, (1.544, 56)),  # 1
    (-22.398, 0.23, None),
    (-65.733, 0.897, (1.679, 18.4)),
    (-133.595, 0.08, None),
    (-28.799, 0.55, (1.566, 37.4)),  # 5
    (8.686, 0.978, None),
    (-14.104, 0.577, (1.544, 56)),
    (-22.383, 0.118, None),
    (-6.415, 0.677, (1.686, 18.4)),
    (-7.165, -0.08, None),  # 10
    (0.0, 0.25, None),  # 11: stop
    (2.948, 0.787, (1.544, 56)),
    (3.413, 12.0, None),
    (0.0, 0.452, (1.517, 64.2)),
    (0.0, 8.045, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.22808, 1.9152e-04, -4.2275e-05, 3.8156e-06, -1.7035e-07, 3.8045e-09, -2.9604e-11, 0.0),
    2: (0.016785, 5.4874e-04, 6.6033e-05, -1.242e-06, -2.4724e-07, 2.1419e-08, -5.356e-10, 0.0),
    3: (-90.0, -3.4602e-03, 7.132e-04, -7.5401e-05, 4.6006e-06, -1.4297e-07, 1.6811e-09, 0.0),
    4: (-90.0, -4.8215e-03, 1.4857e-03, -2.0386e-04, 1.5548e-05, -5.8879e-07, 8.4465e-09, 0.0),
    5: (32.163, 2.4336e-04, 7.1474e-04, -1.0704e-04, 8.129e-06, -2.3708e-07, -1.4392e-09, 1.1963e-10),
    6: (1.0472, -7.5977e-04, -8.7599e-06, 1.3679e-06, -5.2589e-08, -1.177e-08, 5.1181e-10, 0.0),
    7: (-17.06, 1.2281e-03, -5.4754e-05, -1.4198e-06, 2.6143e-07, 2.1716e-08, -8.1961e-10, 0.0),
    8: (20.785, 4.0846e-04, 1.5018e-04, -2.221e-05, 3.7143e-06, -3.5446e-07, 2.1479e-08, -5.6434e-10),
    9: (-30.505, 3.5251e-03, -4.459e-04, 7.6323e-05, -7.2828e-06, 4.4572e-07, -1.3579e-08, 1.1429e-10),
    10: (-28.554, 2.8773e-03, -5.6755e-04, 1.2191e-04, -1.4747e-05, 1.1106e-06, -4.5359e-08, 8.0587e-10),
    12: (-4.4377, 4.4153e-03, -1.3533e-03, 1.7065e-04, -1.5801e-05, 9.3426e-07, -2.9962e-08, 3.8374e-10),
    13: (-6.7506, 7.2112e-03, -1.8412e-03, 2.3388e-04, -2.1594e-05, 1.3211e-06, -4.6255e-08, 6.8791e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 12}  # number: front surface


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
