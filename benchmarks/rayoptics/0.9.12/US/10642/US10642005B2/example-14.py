"""US10642005B2/example-14: wide-angle lens, 4 elements, 1 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 14.52
STOP = 7
EPD = 1 / 4.5
HALF_FIELD = 82.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.115, 0.35, (1.5311, 56)),  # 1
    (1.284, 0.83, None),
    (-6.99, 0.35, (1.5311, 56)),
    (0.761, 0.13, None),
    (0.796, 0.58, (1.585, 30)),  # 5
    (-1.084, 0.03, None),
    (0.0, 0.06, None),  # 7: stop
    (0.0, 0.69, None),
    (1.6, 0.67, (1.5311, 56)),
    (26.283, 0.76, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.43376e-01, -5.80962e-02, -1.71168e-04),
    4: (0.0, 2.81041e-01, -2.49472e-02, 6.07988e-03),
    5: (0.0, -1.74806e-01, -2.07877e-02, -3.00909e-03),
    6: (0.0, 1.41013e-01, 4.86899e-03, -2.48119e-03),
    9: (0.0, -2.32522e-01, 2.90456e-03, -8.06557e-05),
    10: (0.0, -4.34499e-03, -1.62862e-01, 2.32962e-02),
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
