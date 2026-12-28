"""US11092782B2/embodiment-5: wide-angle lens, 7 elements, 3.03 mm. RayOptics 0.9.12.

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
EPD = 3.03 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 46.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1417, None),  # 1: stop
    (1.9044, 0.5263, (1.546, 56.11)),
    (4.7194, 0.1, None),
    (4.8551, 0.2613, (1.656, 21.52)),
    (4.7573, 0.1, None),  # 5
    (4.1831, 0.196, (1.656, 21.52)),
    (4.9771, 0.1352, None),
    (2.17, 0.1842, (1.656, 21.52)),
    (1.975, 0.1178, None),
    (-6.4808, 0.8478, (1.546, 56.11)),  # 10
    (-1.0528, 0.1, None),
    (5.1911, 0.28, (1.656, 21.52)),
    (3.3372, 0.1436, None),
    (2.9536, 0.3015, (1.546, 56.11)),
    (0.906, 0.5922, None),  # 15
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.1891, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0283, -4.3543e-02, 2.3883e-01, -1.755e+00, 6.5969e+00, -1.3981e+01, 1.5356e+01, -6.8453e+00, 0.0, 0.0),
    3: (5.9944, -1.2556e-01, -1.1085e-02, -3.015e-01, 1.2394e+00, -3.1078e+00, 3.4981e+00, -1.4104e+00, 0.0, 0.0),
    4: (21.4988, -1.2293e-01, -1.4793e-01, 9.741e-01, -3.2627e+00, 5.3088e+00, -4.8034e+00, 1.8846e+00, 0.0, 0.0),
    5: (-55.0065, 1.4524e-02, -3.2293e-01, 9.1377e-01, -1.3165e+00, 2.8371e-01, 6.305e-01, -3.2224e-01, 0.0, 0.0),
    6: (-6.6359, -2.6696e-02, 2.8285e-01, -3.394e+00, 1.0938e+01, -1.8418e+01, 1.5537e+01, -5.072e+00, 0.0, 0.0),
    7: (-17.126, -4.3099e-02, 4.3066e-01, -2.2806e+00, 5.0136e+00, -6.1684e+00, 4.0793e+00, -1.0918e+00, 0.0, 0.0),
    8: (-49.5768, 8.1381e-02, -1.1156e+00, 3.1781e+00, -5.6183e+00, 6.0758e+00, -3.5734e+00, 8.6015e-01, 0.0, 0.0),
    9: (-25.9076, 7.502e-02, -6.4177e-01, 1.4463e+00, -2.0432e+00, 1.8226e+00, -9.0842e-01, 1.8819e-01, 0.0, 0.0),
    10: (-87.304, 5.597e-02, 5.9903e-02, -3.5244e-01, 6.3702e-01, -5.4662e-01, 2.2842e-01, -3.8232e-02, 0.0, 0.0),
    11: (-2.8048, -1.785e-02, -2.4705e-01, 5.9413e-01, -7.6212e-01, 5.731e-01, -2.1786e-01, 3.2146e-02, 0.0, 0.0),
    12: (-99.0, 2.6631e-01, -9.7731e-01, 1.1987e+00, -6.4865e-01, -1.7937e-01, 4.7867e-01, -2.8474e-01, 7.6303e-02, -7.9143e-03),
    13: (-33.5072, 5.1286e-01, -1.4794e+00, 2.0266e+00, -1.7754e+00, 1.0108e+00, -3.6709e-01, 8.1517e-02, -1.0051e-02, 5.2608e-04),
    14: (0.6143, -2.6787e-01, 1.4277e-01, -1.5943e-01, 1.6076e-01, -9.0353e-02, 2.8916e-02, -5.3256e-03, 5.2838e-04, -2.1964e-05),
    15: (-5.3762, -2.3141e-01, 2.2748e-01, -1.77e-01, 1.0086e-01, -3.8651e-02, 9.4414e-03, -1.399e-03, 1.1423e-04, -3.9346e-06),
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
