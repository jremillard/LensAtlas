"""US10642005B2/example-5: wide-angle lens, 4 elements, 1 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 14.36
STOP = 7
EPD = 1 / 4.5
HALF_FIELD = 87.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.266, 0.35, (1.5311, 56)),  # 1
    (1.302, 0.89, None),
    (-5.85, 0.35, (1.5311, 56)),
    (0.835, 0.24, None),
    (0.733, 0.81, (1.585, 30)),  # 5
    (-1.5, 0.03, None),
    (0.0, 0.06, None),  # 7: stop
    (0.0, 0.61, None),
    (2.209, 0.95, (1.5311, 56)),
    (-15.578, 0.68, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -5.91753e-02, -3.2938e-02, 1.08336e-03),
    4: (0.0, -2.56359e-01, -1.89685e-01, -9.64225e-02),
    5: (-1.751, 2.94042e-02, -1.17809e-02, 3.0068e-02),
    6: (0.0, 1.33106e-01, -5.35349e-02, 5.2175e-03),
    9: (0.0, -2.09685e-01, 3.58779e-02, -2.39322e-03),
    10: (0.0, -3.14701e-02, -1.06856e-01, -2.11857e-03),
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
