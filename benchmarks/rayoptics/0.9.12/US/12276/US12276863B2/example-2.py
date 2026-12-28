"""US12276863B2/example-2: wide-angle lens, 3 elements, 0.235 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.0
STOP = 6
EPD = 0.235 / 2.88
HALF_FIELD = 59.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, (1.5168, 64.2)),  # 1
    (0.0, 0.01, (1.51, 57.5)),
    (0.118, 0.14, None),
    (0.16, 0.1, (1.56318, 39.6)),
    (0.0, 0.1, (1.5168, 64.2)),  # 5
    (0.0, 0.09, None),  # 6: stop
    (0.232, 0.06, (1.51, 57.5)),
    (0.0, 0.1, (1.5168, 64.2)),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.02, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.811341, -1.78031e+01, 1.00708e+03, 3.94833e+03, -2.8587e+06, 5.07388e+07),
    4: (-5.24295, 1.20898e+02, -4.98544e+03, 1.15921e+05, -3.0041e+06, 3.92272e+07),
    7: (-18.056, 4.34353e+01, -1.72697e+03, -5.87235e+04, 7.12574e+06, -1.59311e+08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7}  # number: front surface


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
