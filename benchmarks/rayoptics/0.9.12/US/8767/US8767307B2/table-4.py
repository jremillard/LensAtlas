"""US8767307B2/table-4: wide-angle lens, 5 elements, 1 mm, f/7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 10.3535
STOP = 3
EPD = 1 / 7.1
HALF_FIELD = 65.9

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.2071, 1.51825),  # 1
    (0.0, 0.0, None),
    (0.0, 0.058, None),  # 3: stop
    (-0.7128, 0.1035, 1.93429),
    (0.9212, 0.4097, 1.73234),  # 5
    (-0.5335, 0.0207, None),
    (-11.873, 0.4086, 1.53336),
    (-1.76, 0.0242, None),
    (-13.2586, 0.3382, 1.73234),
    (-2.2819, 0.0207, None),  # 10
    (3.6636, 0.2761, 1.53336),
    (2.0883, 0.6897, None),
    (0.0, 0.4141, 1.51825),
    (0.0, 0.069, None),
    (0.0, 0.0, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.4108, 4.7734e-01, -1.2498e+00, 0.0),
    8: (0.2745, -5.539e-01, 3.3596e-01, -3.9294e-01),
    11: (0.0838, 1.1642e-01, -1.6562e-01, 1.1267e-01),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))
