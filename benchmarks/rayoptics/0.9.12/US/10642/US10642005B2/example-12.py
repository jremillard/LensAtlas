"""US10642005B2/example-12: wide-angle lens, 4 elements, 1 mm, f/3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 14.43
STOP = 7
EPD = 1 / 3.7
HALF_FIELD = 82.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.63, 0.35, (1.5311, 56)),  # 1
    (1.461, 0.97, None),
    (-4.199, 0.35, (1.5311, 56)),
    (2.874, 0.27, None),
    (1.429, 0.68, (1.585, 30)),  # 5
    (-1.053, 0.03, None),
    (0.0, 0.06, None),  # 7: stop
    (0.0, 0.52, None),
    (2.493, 0.77, (1.5311, 56)),
    (5.195, 0.64, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.11948e-02, -2.52078e-04, -1.35304e-03),
    4: (0.0, 7.3769e-02, 4.51549e-01, 6.87041e-02),
    5: (0.0, -4.2439e-01, 0.0, 0.0),
    6: (0.0, -5.37916e-02, -2.29133e-02, 7.82891e-04),
    9: (0.0, -2.31127e-01, -6.23266e-02, -5.2798e-02),
    10: (0.0, 7.24503e-02, -2.88971e-01, 6.82544e-02),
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
