"""US11480766B2/embodiment-1: miniature camera lens, 6 elements, 6.369 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # the stop is -0.478 in front of it, no result depends on that
EPD = 6.369 / 2
HALF_FIELD = 42.075

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.702, 0.778, (1.5267, 76.6)),  # 1: stop
    (10.92677, 0.313, None),
    (137.95965, 0.27, (1.6153, 25.94)),
    (17.24707, 0.399, None),
    (-27.50813, 1.191, (1.5661, 37.71)),  # 5
    (-4.35213, 0.209, None),
    (-2.12037, 0.34, (1.67, 19.39)),
    (-3.4797, 0.51, None),
    (2.19633, 0.62, (1.5346, 55.69)),
    (3.10503, 1.264, None),  # 10
    (13.27857, 0.653, (1.5348, 55.69)),
    (2.79645, 0.557, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.033456, -1.1477e-03, 4.0143e-03, -6.1014e-03, 5.5371e-03, -2.9e-03, 8.0243e-04, -9.6897e-05, 0.0, 0.0),
    2: (0.0, -9.7195e-03, 2.3109e-03, -2.1071e-03, 2.0615e-03, -1.4098e-03, 4.45e-04, -5.7841e-05, 0.0, 0.0),
    3: (0.0, -3.8155e-02, 1.5895e-02, -1.6154e-03, 1.2215e-04, -6.3398e-04, 3.8536e-04, -5.9936e-05, 0.0, 0.0),
    4: (0.0, -3.7592e-02, 1.6202e-02, -2.3833e-03, 1.0476e-03, -1.2685e-03, 6.0762e-04, -8.8216e-05, 0.0, 0.0),
    5: (0.0, -2.3304e-02, -1.8027e-02, 4.3452e-02, -7.2228e-02, 7.2284e-02, -4.4878e-02, 1.6725e-02, -3.4129e-03, 2.9137e-04),
    6: (0.0, -5.7191e-03, -2.8934e-02, 4.756e-02, -5.4304e-02, 3.7497e-02, -1.5669e-02, 3.9041e-03, -5.3817e-04, 3.1249e-05),
    7: (-2.0588, -7.1848e-03, 2.5989e-02, -2.2308e-02, 9.403e-03, -1.0121e-03, -5.0683e-04, 1.6229e-04, -1.1444e-05, -6.2405e-07),
    8: (-5.2752, -6.059e-02, 7.0812e-02, -5.2635e-02, 2.867e-02, -1.0559e-02, 2.5437e-03, -3.836e-04, 3.2705e-05, -1.1958e-06),
    9: (-2.5634, -7.1922e-02, 4.5395e-02, -2.5471e-02, 9.4336e-03, -2.3829e-03, 4.0345e-04, -4.369e-05, 2.717e-06, -7.3008e-08),
    10: (-10.05, -5.1014e-03, 3.788e-03, -3.8672e-03, 1.3422e-03, -2.6358e-04, 3.1618e-05, -2.2657e-06, 8.8769e-08, -1.4634e-09),
    11: (3.3145, -8.6425e-02, 2.8078e-02, -7.2053e-03, 1.243e-03, -1.3413e-04, 9.0041e-06, -3.675e-07, 8.3833e-09, -8.2244e-11),
    12: (-11.259, -3.6706e-02, 1.0398e-02, -2.2052e-03, 3.042e-04, -2.6752e-05, 1.4983e-06, -5.2163e-08, 1.0364e-09, -9.0157e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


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
