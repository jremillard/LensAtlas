"""US11543628B2/embodiment-1: miniature camera lens, 8 elements, 6.765 mm, f/1.75. RayOptics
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
STOP = 1  # the stop is -0.876 in front of it, no result depends on that
EPD = 6.765 / 1.75
HALF_FIELD = 40.955

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.49718, 1.092, (1.5267, 76.6)),  # 1: stop
    (13.43018, 0.05, None),
    (11.51021, 0.351, (1.625, 25.25)),
    (5.34307, 0.466, None),
    (26.30713, 0.38, (1.625, 25.25)),  # 5
    (13.79843, 0.088, None),
    (105.12352, 0.552, (1.5346, 55.69)),
    (-20.74078, 0.201, None),
    (52.12262, 0.5, (1.5346, 55.69)),
    (-22.67868, 0.441, None),  # 10
    (22.45673, 0.5, (1.5661, 37.71)),
    (36.20973, 0.46, None),
    (9.56399, 0.73, (1.5444, 55.82)),
    (10.38777, 0.391, None),
    (95.80034, 0.706, (1.5346, 55.69)),  # 15
    (3.53477, 0.5, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.333, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -1.6723e-02, 4.6147e-02, -6.7756e-02, 5.9977e-02, -3.3401e-02, 1.1814e-02, -2.5787e-03, 3.1703e-04, -1.6833e-05),
    2: (0.0, 1.5101e-04, -7.6419e-03, 1.276e-02, -1.0662e-02, 5.5962e-03, -1.9258e-03, 4.208e-04, -5.2189e-05, 2.6994e-06),
    3: (0.0, 8.9119e-03, -3.1611e-02, 5.7696e-02, -5.8866e-02, 3.8013e-02, -1.565e-02, 3.9795e-03, -5.6638e-04, 3.4319e-05),
    4: (0.0, 4.8027e-03, 3.2076e-03, -1.2425e-02, 2.9497e-02, -3.5007e-02, 2.405e-02, -9.5928e-03, 2.0685e-03, -1.8487e-04),
    5: (0.0, 1.308e-03, -9.4873e-02, 2.0769e-01, -2.8635e-01, 2.5015e-01, -1.3832e-01, 4.699e-02, -8.942e-03, 7.294e-04),
    6: (0.0, 1.0177e-03, -4.3317e-02, 6.3576e-02, -7.3501e-02, 5.4112e-02, -2.4146e-02, 6.5095e-03, -9.812e-04, 6.3289e-05),
    7: (0.0, 2.6435e-02, -6.867e-02, 1.057e-01, -1.1585e-01, 7.7952e-02, -3.1705e-02, 7.7106e-03, -1.0367e-03, 5.9359e-05),
    8: (0.0, 7.877e-03, -4.685e-02, 5.9329e-02, -5.0009e-02, 2.7128e-02, -9.4723e-03, 2.0851e-03, -2.6513e-04, 1.496e-05),
    9: (0.0, 1.3024e-02, -5.8029e-02, 5.5556e-02, -3.5766e-02, 1.5248e-02, -4.2725e-03, 7.7907e-04, -8.4536e-05, 4.0948e-06),
    10: (0.0, 2.3052e-02, -5.6074e-02, 4.5614e-02, -2.607e-02, 1.0362e-02, -2.7789e-03, 4.7827e-04, -4.7082e-05, 1.9884e-06),
    11: (0.0, 3.4256e-02, -3.957e-02, 1.4699e-02, -2.0492e-03, -6.917e-04, 3.742e-04, -7.3311e-05, 6.639e-06, -2.1524e-07),
    12: (0.0, 3.6612e-02, -3.8093e-02, 1.6532e-02, -4.4494e-03, 7.7033e-04, -8.5281e-05, 5.8337e-08, -2.2546e-07, 3.7799e-09),
    13: (0.0, 7.1699e-03, -2.195e-02, 6.2175e-03, -8.3335e-04, 6.2452e-05, -2.6919e-06, 6.3933e-08, -7.0328e-10, 1.2535e-12),
    14: (0.0, 2.4325e-02, -2.243e-02, 7.0193e-03, -1.2263e-03, 1.3186e-04, -9.0588e-06, 3.9324e-07, -9.9822e-09, 1.1354e-10),
    15: (0.0, -2.123e-02, -1.6842e-03, 2.418e-03, -5.5687e-04, 6.2719e-05, -4.0191e-06, 1.5002e-07, -3.0536e-09, 2.6299e-11),
    16: (-1.0, -4.2641e-02, 7.2519e-03, -8.2657e-04, 5.8164e-05, -2.486e-06, 5.5013e-08, -2.8724e-11, -2.4788e-11, 3.518e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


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
