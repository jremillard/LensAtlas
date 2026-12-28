"""US12736787B2/embodiment-2: miniature camera lens, 3 elements, 1.037 mm, f/2.005. RayOptics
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
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 1.037 / 2.005
HALF_FIELD = 40.68

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.032, None),  # 1: stop
    (0.75145285, 0.234, (1.544, 55.9604)),
    (-4.84620455, 0.127, None),
    (-0.48632932, 0.272, (1.544, 55.9604)),
    (-0.62939258, 0.025, None),  # 5
    (0.40972703, 0.15, (1.6613, 20.3729)),
    (0.43214745, 0.694, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-10.8824, 1.544355e+00, 1.111396e+02, -8.657218e+03, 2.664285e+05, -2.113056e+06, -9.332098e+07, 2.856171e+09, -3.13885e+10, 1.263957e+11),
    3: (272.2223, -2.916006e+00, 2.126933e+02, -1.572666e+04, 6.880928e+05, -1.922589e+07, 3.426172e+08, -3.736413e+09, 2.256512e+10, -5.722554e+10),
    4: (-14.27661, -1.346509e+01, 1.800939e+02, 4.306189e+02, -1.981507e+05, 7.675816e+06, -1.547818e+08, 1.800148e+09, -1.135845e+10, 3.013419e+10),
    5: (-2.770845, -2.978364e+01, 1.056582e+03, -2.719373e+04, 4.884297e+05, -6.013333e+06, 4.938007e+07, -2.567866e+08, 7.611092e+08, -9.744764e+08),
    6: (-21.2387, -1.669836e+00, -1.104054e+02, 4.648233e+03, -1.069069e+05, 1.498021e+06, -1.30684e+07, 6.903518e+07, -2.018127e+08, 2.499173e+08),
    7: (-3.19669, -7.128461e+00, 5.956791e+01, -3.968012e+02, 1.650206e+03, -2.141208e+03, -2.045229e+04, 1.345699e+05, -3.402561e+05, 3.261618e+05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def build(table, epd, angle=0.0, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
