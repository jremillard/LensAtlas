"""US9411131B2/embodiment-4: miniature camera lens, 6 elements, 3.413 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.413 / 1.8
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.03695, None),  # 1: stop
    (2.96042, 0.768201, (1.565, 58)),
    (-8.04403, 0.614538, None),
    (-2.68469, 0.23, (1.607, 26.6)),
    (11.7397, 0.2, None),  # 5
    (3.0209, 0.242774, (1.607, 26.6)),
    (3.8098, 0.107426, None),
    (4.59701, 0.389017, (1.565, 58)),
    (2.77464, 0.152513, None),
    (3.76103, 1.069755, (1.565, 58)),  # 10
    (-0.93087, 0.094207, None),
    (1.20521, 0.302415, (1.583, 30.2)),
    (0.51729, 0.8, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.342623, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.41204, 2.51678e-03, -2.68429e-02, 1.83114e-02, -1.86113e-02, 0.0, 0.0),
    3: (22.1246, -3.2684e-02, -2.15707e-02, 4.78614e-04, -3.49623e-03, 0.0, 0.0),
    4: (2.76665, 2.07547e-03, -3.08147e-02, -4.57583e-03, 1.73189e-02, 0.0, 0.0),
    5: (16.1105, -1.45149e-02, -1.3928e-02, -1.61388e-03, 1.57534e-03, 0.0, 0.0),
    6: (-9.91571, -1.58152e-02, -1.22847e-02, 1.51549e-03, -2.84623e-03, 0.0, 0.0),
    7: (-4.8333, -2.2713e-02, -1.61449e-03, -4.0983e-03, 4.36895e-04, 0.0, 0.0),
    8: (-34.016, -1.77864e-02, 1.02024e-03, 9.49453e-04, -1.51114e-03, 4.16615e-04, -9.47176e-05),
    9: (-24.683, -3.52892e-02, -6.93435e-03, -7.69417e-04, -8.55506e-07, -6.4581e-05, 1.14775e-05),
    10: (-38.5513, -1.41572e-02, 7.85769e-03, -6.02819e-03, 8.74003e-04, 3.00444e-06, -8.22279e-09),
    11: (-4.08105, -3.39946e-02, 1.67683e-02, 1.78122e-05, -2.41133e-04, 0.0, 0.0),
    12: (-15.1279, -2.17514e-02, -1.98206e-03, 1.3092e-03, -1.32874e-04, 2.79173e-05, -2.40723e-06),
    13: (-3.55175, -4.2634e-02, 1.06661e-02, -2.1747e-03, 6.76217e-05, 0.0, 0.0),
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
