"""US11460676B2/example-6: wide-angle lens, 7 elements, 1.105 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 18.0
STOP = 10
EPD = 1.105 / 4
HALF_FIELD = 79.9

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.4, 1.88815),  # 1
    (1.5105, 0.53, None),
    (0.0, 0.3, 1.523),
    (0.0, 0.1992, None),
    (-3.7804, 0.32, 1.88815),  # 5
    (1.5243, 0.7221, 1.85504),
    (-8.7864, 0.24059, None),
    (1.666, 0.5194, 1.48915),
    (1.9734, 1.67063, None),
    (0.0, 0.0283, None),  # 10: stop
    (3.8348, 0.6882, 1.59732),
    (-52.3813, 1.3034, None),
    (47.4038, 0.9, 1.68084),
    (-1.3706, 0.35, 1.86784),
    (-2.2661, 0.2402, None),  # 15
    (0.0, 0.2, 1.54617),
    (0.0, 0.16, 1.3786),
    (0.0, 0.22, None),
    (0.0, 5.541, 1.64129),
    (0.0, 0.3171, 1.507),  # 20
    (0.0, 0.000088, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-5.9414, 0.0, 0.0, 0.0),
    13: (341.6896, -1.4297e-02, 7.303e-04, 7.3026e-04),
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
