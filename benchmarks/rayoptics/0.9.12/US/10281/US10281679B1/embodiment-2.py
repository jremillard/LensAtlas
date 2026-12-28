"""US10281679B1/embodiment-2: miniature camera lens, 7 elements, 3.88 mm, f/2.18. RayOptics 0.9.12.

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
EPD = 3.88 / 2.18
HALF_FIELD = 37.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (35.3, 0.22, (1.6613, 20.37)),
    (9.445, 0.025, None),
    (2.175, 0.451, (1.755, 51.16)),
    (12.181, 0.48, None),  # 5
    (16.986, 0.21, (1.6355, 23.97)),
    (6.07, 0.134, None),
    (-10.41, 0.326, (1.6613, 20.37)),
    (-10.65, 0.439, None),
    (-2.52, 0.813, (1.5352, 56.09)),  # 10
    (-1.089, 0.03, None),
    (7.263, 0.606, (1.5352, 56.09)),
    (4.977, 0.05, None),
    (3.032, 0.32, (1.6713, 19.24)),
    (1.257, 0.694, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.2567e-02, -3.2913e-03, -2.9758e-03, -6.1208e-02, 6.1389e-02, 1.1255e-02, -2.5546e-02),
    3: (-112.94, 4.8583e-02, -7.4831e-02, 1.6925e-02, -2.4518e-02, -3.9911e-02, 1.1852e-01, -6.7166e-02),
    4: (1.1003, 3.5539e-02, -5.2028e-02, 8.8047e-02, -4.7042e-02, -6.0522e-02, 1.3279e-01, -5.6166e-02),
    5: (99.789, -3.656e-02, 6.2207e-02, -7.917e-02, 1.7639e-01, -3.4562e-02, -1.7747e-01, 1.4937e-01),
    6: (0.0, -1.1116e-01, -4.6147e-02, 6.1306e-02, -6.0566e-03, 7.2745e-03, 0.0, 0.0),
    7: (0.0, -1.9852e-02, 1.762e-03, 1.8847e-02, -4.121e-03, -7.7691e-03, 0.0, 0.0),
    8: (2.4063, -2.2508e-02, 5.5296e-02, 6.4206e-03, -1.9754e-02, 2.9359e-03, 5.4633e-03, -5.0917e-03),
    9: (4.0841, -5.8812e-02, 3.8397e-02, -7.66e-03, 1.0557e-02, 1.8759e-03, -4.8595e-04, -3.5548e-04),
    10: (-0.21217, 1.2729e-02, 1.8515e-02, 5.6061e-04, -1.8717e-03, -4.4259e-04, 1.8287e-04, -8.5678e-07),
    11: (-3.2367, -5.5467e-02, 3.8403e-02, -5.5927e-03, -4.6419e-04, -3.4163e-05, -9.4757e-06, -3.5867e-07),
    12: (-0.10563, -7.9711e-03, -1.1205e-03, -2.6719e-04, -5.513e-05, -9.234e-06, 2.9463e-06, 3.8682e-07),
    13: (-1.4938, -1.5106e-02, -2.6377e-03, 2.086e-04, -8.3852e-05, 2.0958e-06, 1.0143e-06, 3.9581e-08),
    14: (-4.812, -3.7865e-02, 4.1502e-03, -2.6426e-04, 1.3258e-05, 2.9379e-06, -2.7292e-07, -4.6045e-08),
    15: (-5.6835, -2.5646e-02, 3.3039e-03, -9.3285e-06, -2.0953e-05, -3.9943e-07, 6.1834e-08, 5.7667e-10),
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
