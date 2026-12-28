"""US10642005B2/example-9: wide-angle lens, 4 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 14.05
STOP = 7
EPD = 1 / 2.8
HALF_FIELD = 82.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (113.344, 0.34, (1.5311, 56)),  # 1
    (1.334, 0.98, None),
    (-3.496, 0.34, (1.5311, 56)),
    (3.599, 0.19, None),
    (1.13, 0.73, (1.585, 30)),  # 5
    (-1.55, 0.03, None),
    (0.0, 0.06, None),  # 7: stop
    (0.0, 0.46, None),
    (2.04, 0.95, (1.5311, 56)),
    (219.95, 0.73, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-23.102, 0.0, 0.0, 0.0),
    4: (30.0, -1.5692e-01, 2.67286e-01, 0.0),
    5: (0.0, -4.22868e-01, 0.0, 0.0),
    6: (0.0, -1.3033e-01, 3.96216e-02, 0.0),
    9: (0.0, -2.64274e-01, -3.90853e-01, 0.0),
    10: (0.0, 1.4696e-01, -3.92625e-01, 6.59913e-02),
}  # fmt: skip


def build(angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = build(HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
out["bf"] = first_order(build(0.0)).bfl
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))
