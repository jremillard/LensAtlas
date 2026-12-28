"""US8767307B2/table-6: wide-angle lens, 5 elements, 1 mm, f/7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 10.7407
STOP = 3
EPD = 1 / 7.1
HALF_FIELD = 81.0

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.2864, 1.51825),  # 1
    (0.0, 0.0, None),
    (0.0, 0.0251, None),  # 3: stop
    (-0.5647, 0.4382, 1.53336),
    (-0.5087, 0.0215, None),  # 5
    (-8.536, 0.5384, 1.53336),
    (-2.6765, 0.0215, None),
    (1.9649, 0.1432, 1.93429),
    (1.2552, 0.9619, 1.73234),
    (-3.7653, 0.0215, None),  # 10
    (3.0262, 0.1432, 1.53336),
    (2.0404, 0.2688, None),
    (0.0, 0.2864, 1.51825),
    (0.0, 0.0716, None),
    (0.0, 0.0, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.573, 3.4135e-01, -1.6667e-01, 0.0),
    7: (0.3236, -5.6866e-01, 2.9915e-01, -2.9358e-01),
    11: (-0.7326, -1.2124e-01, -5.2156e-02, 4.9143e-02),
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
