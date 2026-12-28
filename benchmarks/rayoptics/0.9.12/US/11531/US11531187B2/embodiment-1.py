"""US11531187B2/embodiment-1: wide-angle lens, 7 elements, 5.49 mm. RayOptics 0.9.12.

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
EPD = 5.49 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 50.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.3733, 0.254, (1.66, 20.4)),  # 1
    (-5.9733, 0.4407, None),
    (0.0, -0.3064, None),  # 3: stop
    (3.106, 0.544, (1.54, 56.1)),
    (4.6759, 0.3322, None),  # 5
    (10.03, 0.8103, (1.54, 55.6)),
    (-6.3929, 0.8845, None),
    (-2.1655, 0.2911, (1.67, 19.2)),
    (-3.6239, 0.0911, None),
    (-32.4752, 0.5714, (1.54, 56.1)),  # 10
    (-3.8181, 0.4568, None),
    (3.2835, 0.5102, (1.66, 20.4)),
    (3.2712, 1.1677, None),
    (4.9155, 0.7021, (1.54, 56.1)),
    (2.138, 0.3804, None),  # 15
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-35.3088, -7.4e-04, 1.5996e-02, -7.96e-03, 2.555e-03, -5.7e-04, 5.81e-05, 8.3e-06, -3.3e-06, 2.8862e-07),
    2: (-52.703, -7.03e-03, 4.5576e-02, -4.264e-02, 3.0271e-02, -1.505e-02, 4.827e-03, -9.2e-04, 8.64e-05, -2.4771e-06),
    4: (-0.1103, -2.844e-02, 4.8268e-02, -8.532e-02, 1.1628e-01, -1.1082e-01, 6.92e-02, -2.68e-02, 5.809e-03, -5.3768e-04),
    5: (-11.5688, -2.032e-02, 8.445e-03, -5.97e-03, 2.183e-03, 2.45e-04, -9.1e-04, 5.18e-04, -1.4e-04, 1.6648e-05),
    6: (12.6389, -1.166e-02, 2.35e-05, -5.98e-03, 1.1885e-02, -1.319e-02, 8.391e-03, -3.05e-03, 5.83e-04, -4.5008e-05),
    7: (4.432, -8.22e-03, 1.88e-04, -3e-03, 3.234e-03, -2.79e-03, 1.457e-03, -4.3e-04, 6.03e-05, -2.8115e-06),
    8: (0.1177, -2.991e-02, 4.574e-02, -6.603e-02, 8.5586e-02, -7.305e-02, 3.7844e-02, -1.152e-02, 1.899e-03, -1.3029e-04),
    9: (0.0708, -2.878e-02, -1.13e-02, 2.9251e-02, -2.012e-02, 6.788e-03, -1.16e-03, 8.24e-05, 0.0, 0.0),
    10: (2.4573, 2.9704e-02, -4.343e-02, 3.4133e-02, -1.705e-02, 5.516e-03, -1.18e-03, 1.61e-04, -1.3e-05, 4.7391e-07),
    11: (-0.2776, 4.028e-02, -1.517e-02, -3.23e-03, 6.437e-03, -3.17e-03, 8.32e-04, -1.2e-04, 1e-05, -3.3602e-07),
    12: (-3.4625, 1.091e-03, -3.8e-03, 6.79e-04, -2.6e-04, 6.47e-05, -7.8e-06, 2.83e-07, 1.85e-08, -1.2625e-09),
    13: (-0.3894, -1.904e-02, 5.916e-03, -3.19e-03, 8.06e-04, -1.2e-04, 1.06e-05, -5.7e-07, 1.65e-08, -2.0115e-10),
    14: (-0.334, -8.188e-02, 1.7451e-02, -3.41e-03, 5.46e-04, -5.8e-05, 3.9e-06, -1.6e-07, 3.51e-09, -3.3333e-11),
    15: (-1.0336, -7.748e-02, 1.8038e-02, -3.06e-03, 3.4e-04, -2.4e-05, 1.11e-06, -3.1e-08, 4.95e-10, -3.3842e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
