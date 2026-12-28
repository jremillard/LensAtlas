"""US10444472B2/embodiment-3: miniature camera lens, 7 elements, 3.873 mm, f/2.15. RayOptics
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
EPD = 3.873 / 2.15
HALF_FIELD = 37.415

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.538, 0.205, (1.6713, 19.24)),
    (1.214, 0.163, None),
    (1.739, 0.655, (1.729, 54.04)),
    (6.034, 0.339, None),  # 5
    (-65.659, 0.449, (1.5346, 56.07)),
    (-4.303, 0.238, None),
    (-2.388, 0.28, (1.6613, 20.37)),
    (-13.869, 0.15, None),
    (-5.149, 0.962, (1.8208, 42.71)),  # 10
    (-1.56, 0.03, None),
    (2932.404, 0.616, (1.5346, 56.07)),
    (10.711, 0.03, None),
    (3.358, 0.3, (1.5352, 56.12)),
    (1.271, 0.628, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.1551, -3.5646e-02, 2.0817e-03, 5.5538e-02, -1.6931e-01, 1.7298e-01, -7.6592e-02, 9.8904e-03),
    3: (-3.7993, 1.443e-02, -9.0472e-02, 1.086e-01, -5.2093e-02, -7.7179e-02, 9.7703e-02, -3.4857e-02),
    4: (0.53886, -6.5599e-02, 5.7763e-03, 3.461e-02, -6.1991e-03, -5.9552e-03, 7.2322e-03, -9.8519e-03),
    5: (0.0, -3.1386e-02, 6.6028e-02, -6.3637e-02, 1.1586e-01, 1.0944e-02, -7.1122e-03, -4.945e-02),
    6: (0.0, -4.1219e-02, 1.1601e-02, 2.857e-02, 8.6436e-02, -5.5331e-02, -2.1962e-02, 1.1957e-02),
    7: (-29.944, -4.3496e-02, -1.4492e-02, 5.3384e-02, -1.5791e-02, 1.8382e-04, 7.062e-03, -3.694e-03),
    8: (0.0, -1.0542e-01, -3.625e-02, 6.7039e-02, -3.6965e-02, 1.9083e-02, 3.3076e-03, 3.2475e-03),
    9: (0.0, -1.1897e-01, 2.8508e-02, 4.1102e-03, 8.045e-03, -3.0401e-03, 5.7904e-04, 1.905e-04),
    10: (4.866, -4.8806e-04, 1.9864e-02, -3.2984e-03, -1.1541e-03, 7.3727e-05, 7.3618e-05, 4.0601e-05),
    11: (-4.5646, -3.5676e-02, 3.2042e-02, -5.4301e-03, -8.1081e-04, -2.4452e-05, 8.4508e-05, -1.1876e-06),
    12: (0.0, -1.1601e-02, 5.8212e-03, -1.3886e-03, -8.3478e-05, 3.2991e-05, 0.0, 0.0),
    13: (21.629, -1.7797e-02, -3.2179e-03, 4.2455e-04, -1.0386e-05, -5.4155e-06, -3.7743e-06, 4.3034e-07),
    14: (-4.4022, -3.306e-02, 1.1518e-03, -3.4754e-04, -1.2285e-05, 4.5347e-06, 1.5093e-06, -2.495e-08),
    15: (-4.3828, -2.7661e-02, 4.8066e-03, -5.274e-04, -7.4223e-06, 6.0481e-06, -5.7462e-08, -3.1119e-08),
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
