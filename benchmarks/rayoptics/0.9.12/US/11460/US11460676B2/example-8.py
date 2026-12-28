"""US11460676B2/example-8: wide-angle lens, 7 elements, 1.101 mm, f/3.97. RayOptics 0.9.12.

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
EPD = 1.101 / 3.97
HALF_FIELD = 80.7

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.4, 1.88815),  # 1
    (1.5115, 0.53, None),
    (0.0, 0.3, 1.523),
    (0.0, 0.1992, None),
    (-3.7868, 0.32, 1.88815),  # 5
    (1.5255, 0.7215, 1.85504),
    (-8.7499, 0.24009, None),
    (1.6645, 0.5189, 1.48915),
    (1.9756, 1.66916, None),
    (0.0, 0.0278, None),  # 10: stop
    (3.8113, 1.6993, 1.59732),
    (-54.3575, 0.7091, None),
    (48.7589, 0.9, 1.68084),
    (-1.3696, 0.35, 1.86784),
    (-2.2689, 0.2402, None),  # 15
    (0.0, 0.2, 1.54617),
    (0.0, 0.16, 1.3786),
    (0.0, 0.22, None),
    (0.0, 5.541, 1.64129),
    (0.0, 0.3099, 1.507),  # 20
    (0.0, -0.00013, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-5.8413, 0.0, 0.0, 0.0),
    13: (341.6894, -1.4541e-02, 8.1408e-04, 9.062e-04),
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
