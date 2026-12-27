"""US11906703B2/embodiment-1: miniature camera lens, 9 elements, 6.734 mm, f/2.42. RayOptics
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
EPD = 6.734 / 2.42
HALF_FIELD = 41.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.768, None),  # 1: stop
    (2.947, 0.705, (1.5444, 56.43)),
    (3.934, 0.083, None),
    (4.289, 0.5, (1.5444, 56.43)),
    (17.912, 0.05, None),  # 5
    (5.591, 0.3, (1.68, 18.4)),
    (3.766, 0.764, None),
    (33.258, 0.431, (1.5444, 56.43)),
    (24.367, 0.267, None),
    (30.413, 0.434, (1.5444, 56.43)),  # 10
    (-9.001, 0.134, None),
    (-5.676, 0.38, (1.6032, 28.29)),
    (-14.61, 0.245, None),
    (-10.756, 0.4, (1.645, 22.5)),
    (-16.576, 0.161, None),  # 15
    (3.554, 0.671, (1.5444, 56.43)),
    (75.616, 1.466, None),
    (-9.46, 0.602, (1.5444, 56.43)),
    (3.928, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.197, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.069367, -5.4272e-04, 7.6356e-05, 5.6977e-05, -1.482e-05, 2.7669e-07, 0.0, 0.0, 0.0, 0.0),
    3: (-5.0784, 4.9337e-04, -4.1119e-03, -5.5928e-04, 9.7406e-04, -3.045e-04, 5.1209e-05, -3.8557e-06, 0.0, 0.0),
    4: (-8.8461, 8.2016e-03, -7.2196e-03, 7.0205e-04, 5.741e-04, -1.446e-04, 1.3422e-05, 0.0, 0.0, 0.0),
    5: (-8.7099, -2.4987e-03, 5.478e-03, -3.1115e-03, 1.0975e-03, -2.2324e-04, 2.2064e-05, 2.0443e-07, 0.0, 0.0),
    6: (-2.3759, -2.3279e-02, 1.061e-02, -3.6465e-03, 4.5862e-04, 6.171e-05, -1.4109e-05, 0.0, 0.0, 0.0),
    7: (1.5315, -2.3963e-02, 6.0585e-03, -1.3628e-03, -9.0296e-05, 1.4313e-04, -1.5858e-05, 0.0, 0.0, 0.0),
    8: (-8.705, -1.5338e-02, 3.1345e-03, -3.524e-03, 1.4445e-03, -4.3732e-04, 6.4726e-05, -1.1363e-06, 0.0, 0.0),
    9: (-10.0, -2.8184e-02, 1.2574e-02, -1.0287e-02, 4.8744e-03, -1.4706e-03, 2.2049e-04, -1.1144e-05, 0.0, 0.0),
    10: (3.9482, -3.1685e-02, -6.8769e-03, 1.3287e-02, -1.3867e-02, 7.4362e-03, -2.1561e-03, 3.2115e-04, -1.9055e-05, 0.0),
    11: (5.8126, 1.6372e-02, -5.0118e-02, 2.893e-02, -1.2092e-02, 4.0669e-03, -9.0426e-04, 1.0922e-04, -5.3229e-06, 0.0),
    12: (0.19849, 3.9961e-02, -6.214e-02, 3.5425e-02, -1.0352e-02, 1.7172e-03, -1.4957e-04, 3.3667e-06, 4.4427e-07, -2.7414e-08),
    13: (6.9898, -1.7914e-03, -2.8751e-02, 2.4648e-02, -1.0764e-02, 2.7551e-03, -4.2125e-04, 3.7833e-05, -1.8437e-06, 3.7646e-08),
    14: (5.6186, -1.8193e-04, 4.6731e-03, -7.9343e-04, -9.1712e-04, 4.3008e-04, -8.3444e-05, 8.5869e-06, -4.6116e-07, 1.0175e-08),
    15: (9.4799, -1.4263e-02, 1.2451e-02, -4.7383e-03, 8.2879e-04, -5.9775e-05, -1.2863e-06, 5.0707e-07, -3.1264e-08, 6.5021e-10),
    16: (-0.66848, -1.1375e-02, -1.1225e-03, 5.4091e-04, -8.9144e-05, 6.7462e-06, -2.1904e-07, 2.9523e-10, 1.4836e-10, -2.543e-12),
    17: (1.0059, 2.4915e-02, -1.1167e-02, 2.6972e-03, -3.9299e-04, 3.5177e-05, -1.9458e-06, 6.4774e-08, -1.1875e-09, 9.1911e-12),
    18: (-8.8994, -2.9368e-02, 2.7074e-03, 9.5449e-05, -2.9136e-05, 2.1112e-06, -8.1949e-08, 1.9006e-09, -2.5512e-11, 1.5563e-13),
    19: (-0.92137, -3.1963e-02, 4.8633e-03, -5.8663e-04, 5.35e-05, -3.4729e-06, 1.5009e-07, -4.0706e-09, 6.2759e-11, -4.2024e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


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
