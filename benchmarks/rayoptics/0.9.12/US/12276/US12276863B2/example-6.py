"""US12276863B2/example-6: wide-angle lens, 3 elements, 0.226 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 5.0
STOP = 6
EPD = 0.226 / 2.84
HALF_FIELD = 61.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, (1.5168, 64.2)),  # 1
    (0.0, 0.045, (1.515, 54)),
    (0.1149, 0.14, None),
    (0.1755, 0.096, (1.515, 54)),
    (0.0, 0.1, (1.5168, 64.2)),  # 5
    (0.0, 0.098, None),  # 6: stop
    (0.1943, 0.105, (1.515, 54)),
    (0.0, 0.414, (1.5168, 64.2)),
    (0.0, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-8.38246, 4.47212e+02, -4.82082e+04, 3.54964e+06, -1.58303e+08, 3.76729e+09, -3.72323e+10),
    4: (-1.3588, 1.56995e+02, -4.30232e+04, 6.73782e+06, -5.77854e+08, 2.48373e+10, -4.33446e+11),
    7: (-21.0248, 1.20066e+02, -1.10557e+04, 6.07621e+05, -1.93372e+07, 3.27476e+08, -2.27986e+09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7}  # number: front surface


def build(table, epd, angle=0.0, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
