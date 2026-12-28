"""US10310232B2/embodiment-3: miniature camera lens, 7 elements, 4.074 mm, f/1.78. RayOptics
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
EPD = 4.074 / 1.78
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.364, None),  # 1: stop
    (2.078, 0.551, (1.5441, 56.12)),
    (5.173, 0.04, None),
    (3.636, 0.401, (1.651, 21.51)),
    (3.062, 0.562, None),  # 5
    (-5.269, 0.21, (1.6422, 22.41)),
    (-8.386, 0.038, None),
    (6.866, 0.501, (1.5441, 56.12)),
    (166.218, 0.505, None),
    (-17.257, 0.69, (1.7853, 56.12)),  # 10
    (-1.552, 0.043, None),
    (-4.566, 0.448, (1.7548, 29.91)),
    (-24.186, 0.384, None),
    (-2.783, 0.299, (1.5352, 56.12)),
    (3.065, 0.5, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.15086, 9.3868e-03, 7.8753e-03, -1.7198e-03, 9.9279e-04, 1.5666e-03, 5.7026e-04, -7.4816e-04),
    3: (-100.02, -4.9258e-03, -2.0425e-03, 5.4789e-03, 5.3984e-04, -3.8463e-03, -1.2685e-03, 1.4162e-03),
    4: (-27.953, -2.5114e-02, -2.2561e-03, 3.0123e-03, -4.9213e-03, 4.5174e-04, -2.1916e-05, 1.1492e-03),
    5: (-3.6438, -4.8101e-03, -9.1325e-03, 1.8177e-03, -1.4001e-03, -1.2159e-03, -1.1957e-03, 4.4035e-03),
    6: (16.844, -7.1322e-03, -4.2748e-02, -2.5594e-02, -1.9155e-03, 2.2536e-03, -5.3586e-03, 3.7068e-03),
    7: (21.27, -5.7582e-03, -3.6184e-02, -5.8765e-03, 4.5127e-03, 3.224e-03, 5.796e-04, -1.3548e-03),
    8: (9.234, -6.2109e-02, 1.2153e-02, 3.4036e-03, -3.8968e-04, -1.7827e-04, 1.1067e-04, 2.256e-05),
    9: (100.0, -6.2728e-02, 1.9942e-03, -7.3167e-04, -1.1501e-03, -1.8593e-04, 2.2185e-04, 1.6085e-04),
    10: (-92.568, -3.148e-02, 2.2536e-03, 1.5961e-03, -1.2538e-03, -1.27e-04, 3.5564e-05, 9.2864e-06),
    11: (-3.8098, -4.9663e-02, 1.6055e-02, -7.49e-04, -2.1342e-04, -3.3244e-05, 8.1408e-06, -1.4245e-06),
    12: (1.63, -6.6972e-03, 2.5321e-04, 8.4576e-05, 1.1974e-05, 4.2717e-06, 9.2759e-07, -1.2051e-08),
    13: (36.809, -1.1926e-02, 3.6237e-04, 4.0747e-05, -2.125e-07, -1.5609e-06, -9.7077e-08, 7.1011e-08),
    14: (-0.23514, 3.846e-03, 2.7226e-03, 3.0265e-05, -1.4247e-05, -8.6637e-07, 1.9979e-09, 9.8266e-09),
    15: (-20.316, -2.3182e-02, 3.7111e-03, -4.4086e-04, 2.0714e-05, 7.8541e-07, -1.0551e-08, -5.8176e-09),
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
