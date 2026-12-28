"""US8767307B2/table-7: wide-angle lens, 5 elements, 1 mm, f/7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 10.8206
STOP = 3
EPD = 1 / 7.1
HALF_FIELD = 67.3

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.2885, 1.51825),  # 1
    (0.0, 0.0, None),
    (0.0, 0.0606, None),  # 3: stop
    (-0.6889, 0.4743, 1.53336),
    (-0.5236, 0.0216, None),  # 5
    (-5.0892, 0.5172, 1.53336),
    (-1.5171, 0.0216, None),
    (15.8237, 0.6654, 1.73234),
    (-1.1797, 0.1443, 1.93429),
    (-1.8042, 0.0216, None),  # 10
    (7.1895, 0.3607, 1.53336),
    (2.4561, 0.1918, None),
    (0.0, 0.4328, 1.51825),
    (0.0, 0.0721, None),
    (0.0, 0.0, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.5602, 8.2684e-01, -8.8005e-01, 0.0),
    7: (0.3086, -6.0835e-01, 3.5648e-01, -4.1914e-01),
    11: (-0.8426, -3.214e-02, -2.8034e-02, 9.1159e-04),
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
