"""US12276863B2/example-3: wide-angle lens, 3 elements, 0.284 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 0.284 / 2.88
HALF_FIELD = 54.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2, (1.5168, 64.2)),  # 1
    (0.0, 0.01, (1.51, 57.5)),
    (0.13, 0.18, None),
    (0.205, 0.13, (1.55, 44)),
    (0.0, 0.2, (1.5168, 64.2)),  # 5
    (0.0, 0.04, None),  # 6: stop
    (0.286, 0.06, (1.53, 56)),
    (0.0, 0.2, (1.5168, 64.2)),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.02, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.16949, 2.17835e+01, 5.8594e+02, 1.97923e+04, -1.54923e+06, 3.88932e+07),
    4: (0.234627, -8.16279e+00, -5.63709e+02, 1.06071e+04, 3.25696e+05, -2.41692e+07),
    7: (-37.6746, 1.01499e+02, -8.41613e+03, 7.54769e+03, 4.76035e+07, -2.17281e+09),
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
