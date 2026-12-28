"""US11428906B2/embodiment-3: miniature camera lens, 7 elements, 6.917 mm, f/1.95. RayOptics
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
EPD = 6.917 / 1.95
HALF_FIELD = 40.92

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.55, None),  # 1: stop
    (2.837, 1.135, (1.545, 55.81)),
    (13.153, 0.074, None),
    (7.397, 0.24, (1.67, 19.39)),
    (4.189, 0.454, None),  # 5
    (33.353, 0.423, (1.67, 19.39)),
    (13.603, 0.24, None),
    (16.142, 0.946, (1.545, 55.81)),
    (-17.091, 0.689, None),
    (7.735, 0.423, (1.5661, 37.71)),  # 10
    (4.888, 0.262, None),
    (2.589, 0.495, (1.545, 55.81)),
    (5.105, 1.571, None),
    (-8.067, 0.387, (1.5346, 55.69)),
    (5.696, 0.305, None),  # 15
    (0.0, 0.21, (1.5163, 64.14)),
    (0.0, 0.398, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -1.1774e-04, -1.9234e-03, 4.0317e-03, -4.3656e-03, 2.5594e-03, -8.4933e-04, 1.488e-04, -1.0757e-05, 0.0),
    3: (0.0, -4.8622e-03, 9.5604e-03, -2.2341e-02, 2.9745e-02, -2.5123e-02, 1.347e-02, -4.4087e-03, 7.9943e-04, -6.1409e-05),
    4: (0.0, 2.6144e-03, 6.7077e-03, -1.1372e-02, 1.2104e-02, -8.8696e-03, 4.6337e-03, -1.561e-03, 2.941e-04, -2.3247e-05),
    5: (0.0, 5.8554e-03, 1.304e-02, -2.6099e-02, 3.6158e-02, -3.2438e-02, 1.8696e-02, -6.5298e-03, 1.2458e-03, -9.853e-05),
    6: (0.0, -2.3091e-02, 1.4542e-02, -2.8917e-02, 4.0206e-02, -3.6151e-02, 2.04e-02, -6.9246e-03, 1.2905e-03, -1.0101e-04),
    7: (0.0, -2.7614e-02, 8.642e-03, -5.7239e-03, 3.4072e-03, -1.5869e-03, 5.6704e-04, -1.2978e-04, 1.8847e-05, -1.4897e-06),
    8: (0.0, -1.7115e-02, 2.2159e-03, 1.1634e-04, -1.4916e-03, 1.1992e-03, -5.1408e-04, 1.2942e-04, -1.7187e-05, 9.154e-07),
    9: (0.0, -1.2498e-02, -3.1441e-03, 3.8768e-03, -2.9246e-03, 1.3434e-03, -4.0024e-04, 7.4231e-05, -7.7859e-06, 3.535e-07),
    10: (0.0, -2.3473e-02, 4.9472e-03, -1.1667e-03, -1.4258e-04, 1.6931e-04, -5.0615e-05, 7.9661e-06, -6.804e-07, 2.4805e-08),
    11: (0.0, -5.7281e-02, 1.666e-02, -4.2108e-03, 6.5635e-04, -5.1654e-05, 1.3666e-06, 7.7078e-09, 3.0975e-09, -1.99e-10),
    12: (-1.2385, -2.5441e-02, -6.9874e-04, 1.6391e-05, 4.0793e-05, -1.8914e-05, 3.5915e-06, -3.2261e-07, 1.4825e-08, -3.0082e-10),
    13: (0.0, 1.6076e-02, -1.4688e-02, 3.7164e-03, -6.2588e-04, 7.1204e-05, -5.2148e-06, 2.3371e-07, -5.8134e-09, 6.1144e-11),
    14: (0.0, -4.5863e-02, 6.756e-03, -4.1632e-04, 2.1546e-05, -2.0672e-06, 1.7177e-07, -8.0231e-09, 1.9288e-10, -1.8878e-12),
    15: (-0.061062, -3.9516e-02, 5.7947e-03, -6.2017e-04, 3.9026e-05, -3.0317e-07, -1.5693e-07, 1.1889e-08, -3.6641e-10, 4.256e-12),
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
