"""US10295795B1/embodiment-2: miniature camera lens, 7 elements, 3.948 mm, f/2.05. RayOptics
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
EPD = 3.948 / 2.05
HALF_FIELD = 37.495

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.799, 0.18, (1.76, 29.23)),
    (2.282, 0.102, None),
    (2.9, 0.588, (1.5445, 55.99)),
    (-11.47, 0.03, None),  # 5
    (-137.013, 0.13, (1.6713, 19.24)),
    (17.913, 0.405, None),
    (16.28, 0.512, (1.8052, 25.46)),
    (5.407, 0.365, None),
    (-12.179, 1.049, (1.5352, 56.12)),  # 10
    (-1.11, 0.02, None),
    (7.434, 0.579, (1.5352, 56.12)),
    (4.789, 0.1, None),
    (5.999, 0.465, (1.5352, 56.12)),
    (1.265, 1.154, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.382, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.4086, -1.8374e-02, -8.7635e-03, 1.9916e-03, 4.4644e-03, -1.5073e-03, -2.0247e-03, 0.0),
    3: (-0.9467, -7.5648e-03, -2.6955e-03, 1.4177e-02, 6.8982e-03, -7.7174e-03, 1.0517e-02, 0.0),
    4: (-6.3076, -1.2324e-02, -9.6439e-03, -1.3926e-02, 2.425e-03, 1.0882e-02, -6.81e-03, 0.0),
    5: (111.85, -7.0749e-02, -9.3761e-03, -1.2469e-02, 8.396e-04, 1.7105e-03, -4.6016e-03, 4.8333e-04),
    6: (0.0, -4.7661e-03, 2.6066e-03, 2.197e-03, -9.2056e-03, -2.9029e-03, 1.1109e-05, 7.028e-04),
    7: (0.0, -4.5363e-03, 7.5043e-03, 1.6628e-03, -1.0977e-03, -3.753e-03, -1.7753e-04, 9.5242e-06),
    8: (27.104, -1.0898e-01, -1.1778e-02, -8.1784e-03, 9.1676e-03, 6.2937e-03, 3.9761e-04, -1.8646e-03),
    9: (8.5306, -7.4887e-02, -4.9112e-03, -7.2178e-04, -6.1669e-04, 4.9008e-04, 0.0, 0.0),
    10: (34.842, -2.4514e-03, 1.3326e-02, -8.815e-03, -1.0447e-05, 4.9032e-04, 0.0, 0.0),
    11: (-2.8385, -6.6455e-02, 2.0759e-02, -2.0876e-03, 4.5833e-04, 0.0, 0.0, 0.0),
    12: (7.6995, -2.0456e-02, 1.5698e-03, 2.7802e-06, -5.2717e-05, 0.0, 0.0, 0.0),
    13: (-1.1038, -1.932e-03, -3.2847e-05, 4.8557e-07, 6.7639e-07, 0.0, 0.0, 0.0),
    14: (0.18682, 5.0435e-04, -2.1582e-04, -9.0861e-06, 1.9715e-06, 0.0, 0.0, 0.0),
    15: (-5.0012, -9.9901e-03, 1.9233e-03, -2.1943e-04, 7.2716e-06, 0.0, 0.0, 0.0),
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
