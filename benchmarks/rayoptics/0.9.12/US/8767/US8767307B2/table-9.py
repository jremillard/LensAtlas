"""US8767307B2/table-9: wide-angle lens, 5 elements, 1 mm, f/7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 8.9635
STOP = 3
EPD = 1 / 7.1
HALF_FIELD = 65.0

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.239, 1.51825),  # 1
    (0.0, 0.0, None),
    (0.0, 0.0478, None),  # 3: stop
    (-0.6162, 0.3537, 1.53336),
    (-0.3468, 0.0179, None),  # 5
    (-1.8782, 0.3257, 1.53336),
    (21.765, 0.0179, None),
    (1.7277, 0.1195, 1.93429),
    (1.056, 0.7833, 1.73234),
    (-2.5053, 0.0179, None),  # 10
    (-5.0382, 0.1972, 1.53336),
    (2.0594, 0.1733, None),
    (0.0, 0.3585, 1.51825),
    (0.0, 0.0598, None),
    (0.0, 0.0, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.4851, -5.9706e-01, 3.8918e+00, 0.0),
    7: (-114.7633, -1.0752e+00, 1.0417e+00, -2.3817e+00),
    11: (-4.6981, 1.0055e+00, -1.1993e+00, 2.7826e-01),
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
