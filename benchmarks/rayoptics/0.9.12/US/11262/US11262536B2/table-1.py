"""US11262536B2/table-1: miniature camera lens, 6 elements, 4.798 mm, f/1.75. RayOptics 0.9.12.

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
EPD = 4.798 / 1.75
HALF_FIELD = 39.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.475, None),  # 1: stop
    (2.028, 0.794, (1.5444, 55.82)),
    (6.486, 0.088, None),
    (4.457, 0.282, (1.67, 19.39)),
    (3.729, 0.457, None),  # 5
    (-13.549, 0.763, (1.5444, 55.82)),
    (-1.955, 0.126, None),
    (-2.146, 0.249, (1.6449, 22.54)),
    (-65.936, 0.4, None),
    (3.399, 0.795, (1.64, 23.54)),  # 10
    (-64.065, 0.634, None),
    (-5.43, 0.495, (1.5444, 55.82)),
    (3.084, 0.338, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.218, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.284692, -9.1348e-04, 2.44391e-02, -5.64018e-02, 7.35095e-02, -5.89508e-02, 2.91335e-02, -8.80154e-03, 1.46418e-03, -1.20574e-04),
    3: (-32.1993, -5.67713e-02, 8.32558e-02, -1.91801e-01, 3.40175e-01, -3.83478e-01, 2.66845e-01, -1.13048e-01, 2.68688e-02, -2.7603e-03),
    4: (9.41653, -1.02455e-01, 1.13847e-01, -3.27403e-01, 7.6999e-01, -1.10845e+00, 9.78599e-01, -5.24686e-01, 1.57502e-01, -2.03626e-02),
    5: (7.36617, -5.0377e-02, 7.08281e-02, -2.75959e-01, 7.61053e-01, -1.21907e+00, 1.15405e+00, -6.39637e-01, 1.90532e-01, -2.32981e-02),
    6: (110.2, -1.81939e-02, -4.1538e-02, 2.94156e-01, -9.68247e-01, 1.77893e+00, -1.9819e+00, 1.33183e+00, -4.98939e-01, 8.0269e-02),
    7: (-16.3659, -1.1671e-01, 1.63416e-01, -6.33544e-02, -3.25794e-01, 7.07639e-01, -7.08761e-01, 3.92391e-01, -1.15523e-01, 1.41354e-02),
    8: (-18.4057, -1.1393e-01, 1.76913e-01, -2.11462e-01, 1.76543e-01, -1.18901e-01, 6.33436e-02, -2.37712e-02, 5.37692e-03, -5.63422e-04),
    9: (-1001.03, -8.9642e-02, 3.46015e-02, 2.07e-02, -4.64495e-02, 3.40276e-02, -1.23896e-02, 2.2967e-03, -1.83943e-04, 2.53384e-06),
    10: (-25.8143, 3.21074e-02, -8.36303e-02, 8.59644e-02, -6.16987e-02, 2.82899e-02, -8.1842e-03, 1.42803e-03, -1.3556e-04, 5.3533e-06),
    11: (367.086, 3.67104e-02, -5.35766e-02, 4.11059e-02, -2.29211e-02, 8.42979e-03, -1.98698e-03, 2.88673e-04, -2.35902e-05, 8.30852e-07),
    12: (1.05662, -1.03673e-01, 3.21086e-02, -6.68529e-03, 2.06954e-03, -5.56782e-04, 8.95596e-05, -8.13667e-06, 3.91307e-07, -7.84286e-09),
    13: (-14.4504, -7.26033e-02, 2.81862e-02, -9.29785e-03, 2.33129e-03, -4.07086e-04, 4.67981e-05, -3.33707e-06, 1.32709e-07, -2.23508e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
