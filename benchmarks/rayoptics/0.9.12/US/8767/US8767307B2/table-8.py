"""US8767307B2/table-8: wide-angle lens, 5 elements, 1 mm, f/7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 9.1117
STOP = 1
EPD = 1 / 7.1
HALF_FIELD = 62.6

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.0486, None),  # 1: stop
    (-0.5113, 0.3505, 1.53336),
    (-0.4118, 0.0182, None),
    (-6.4926, 0.4172, 1.53336),
    (9.6467, 0.0182, None),  # 5
    (1.455, 0.1215, 1.93429),
    (1.0228, 0.9176, 1.73234),
    (-3.4882, 0.0182, None),
    (2.9102, 0.2005, 1.53336),
    (1.8246, 0.1994, None),  # 10
    (0.0, 0.3645, 1.51825),
    (0.0, 0.0607, None),
    (0.0, 0.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-0.7823, 3.2237e-01, 7.0227e+00, 0.0),
    5: (-18.6012, -7.9835e-01, 8.6197e-01, -1.131e+00),
    9: (-0.5374, 8.0527e-02, 1.3508e-01, -6.2436e-01),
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
