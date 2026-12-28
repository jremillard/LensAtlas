"""US12197040B2/embodiment-6: miniature camera lens, 8 elements, 6.6 mm, f/1.77. RayOptics 0.9.12.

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
EPD = 6.6 / 1.77
HALF_FIELD = 40.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.6537, 1.148, (1.545, 56.1)),  # 1
    (13.6925, 0.202, None),
    (0.0, -0.125, None),  # 3: stop
    (10.9017, 0.32, (1.686, 18.4)),
    (5.2093, 0.498, None),  # 5
    (11.8647, 0.36, (1.66, 20.4)),
    (14.4607, 0.322, None),
    (-17.971, 0.715, (1.544, 56)),
    (-8.3635, 0.564, None),
    (6.9855, 0.46, (1.566, 37.4)),  # 10
    (14.3156, 0.498, None),
    (-5.722, 0.537, (1.566, 37.4)),
    (-4.2981, -0.87, None),
    (0.0, 0.973, None),
    (7.1488, 0.56, (1.544, 56)),  # 15
    (1.8148, 0.15, None),
    (2.3531, 0.56, (1.544, 56)),
    (2.8444, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.397, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (-0.804851, 5.97358e-03, 5.18257e-04, 3.07399e-05, 6.29064e-05, -5.17779e-05, 1.77292e-05, -2.30812e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-75.3963, -8.20563e-03, 7.60875e-03, -3.13347e-03, 7.96995e-04, -1.20457e-04, 7.287e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (13.4843, -1.83496e-02, 1.45655e-02, -5.79009e-03, 1.49316e-03, -1.67533e-04, -5.49558e-06, 3.0776e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (2.15284, -8.21824e-03, 8.06177e-03, -8.97878e-04, -2.27071e-03, 1.95775e-03, -6.45013e-04, 8.29422e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (15.3891, -2.33241e-02, -1.59266e-03, -2.83549e-03, 2.7826e-03, -1.65487e-03, 5.88867e-04, -7.80552e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (22.7222, -2.03717e-02, -1.28159e-03, -2.65508e-03, 2.17481e-03, -8.75834e-04, 2.42829e-04, -7.06432e-06, -4.54141e-06, 0.0, 0.0, 0.0, 0.0),
    8: (32.6606, -1.11575e-02, 2.52541e-03, -7.82593e-03, 8.92394e-03, -6.91405e-03, 3.38438e-03, -9.6275e-04, 1.47728e-04, -9.52052e-06, 0.0, 0.0, 0.0),
    9: (5.8649, -1.94938e-02, 6.89828e-03, -8.92221e-03, 6.98056e-03, -3.41621e-03, 1.00329e-03, -1.64441e-04, 1.24096e-05, -2.0083e-07, 0.0, 0.0, 0.0),
    10: (-9.36047, -1.51215e-03, -1.47089e-02, 9.46886e-03, -5.76322e-03, 2.52455e-03, -7.63203e-04, 1.4656e-04, -1.59126e-05, 7.36581e-07, 0.0, 0.0, 0.0),
    11: (-1.0, 2.19186e-02, -2.78122e-02, 1.18328e-02, -3.80608e-03, 9.41605e-04, -1.77138e-04, 2.38227e-05, -2.04476e-06, 9.65836e-08, -1.86499e-09, 0.0, 0.0),
    12: (-93.4651, 4.53073e-02, -4.67924e-02, 1.83781e-02, -5.22618e-03, 1.40855e-03, -3.24575e-04, 5.0923e-05, -4.80912e-06, 2.45823e-07, -5.23988e-09, 0.0, 0.0),
    13: (-99.0, 5.0639e-02, -4.61833e-02, 1.66996e-02, -3.52129e-03, 5.08308e-04, -5.72762e-05, 5.20316e-06, -3.41076e-07, 1.33747e-08, -2.27749e-10, 0.0, 0.0),
    15: (-12.8763, -5.20529e-02, 2.61772e-02, -1.30547e-02, 3.73895e-03, -6.22348e-04, 6.25718e-05, -3.6788e-06, 1.01622e-07, 7.03985e-10, -1.18371e-10, 2.16556e-12, 0.0),
    16: (-21.0224, -6.49712e-02, 5.38195e-02, -2.32843e-02, 6.27197e-03, -1.12052e-03, 1.34728e-04, -1.09002e-05, 5.84068e-07, -1.98611e-08, 3.88168e-10, -3.32243e-12, 0.0),
    17: (-29.4001, -4.17537e-02, 1.56737e-02, -2.26927e-03, 1.18353e-05, 4.72824e-05, -8.87884e-06, 9.08593e-07, -5.90108e-08, 2.47979e-09, -6.53405e-11, 9.82278e-13, -6.43483e-15),
    18: (-0.91807, -4.69337e-02, 7.08167e-03, -5.82709e-04, -5.1703e-05, 2.78323e-05, -4.79061e-06, 4.71133e-07, -2.90325e-08, 1.14195e-09, -2.79262e-11, 3.87842e-13, -2.34165e-15),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 15, 8: 17}  # number: front surface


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
