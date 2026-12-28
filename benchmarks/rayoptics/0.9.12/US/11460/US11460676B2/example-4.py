"""US11460676B2/example-4: wide-angle lens, 8 elements, 1.173 mm, f/4.37. RayOptics 0.9.12.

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
EPD = 1.173 / 4.37
HALF_FIELD = 69.6

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.4, 1.88815),  # 1
    (1.767, 0.6201, None),
    (0.0, 0.3, 1.523),
    (0.0, 0.2296, None),
    (-3.8611, 0.32, 1.88815),  # 5
    (1.5941, 0.871, 1.85504),
    (-9.6188, 0.43375, None),
    (2.0496, 1.0018, 1.48915),
    (2.6514, 1.80847, None),
    (0.0, 0.03, None),  # 10: stop
    (4.5635, 0.52, 1.68084),
    (-1.2808, 0.3, 1.79196),
    (-11.8873, 1.2686, None),
    (-69.4642, 0.9, 1.68084),
    (-1.4727, 0.35, 1.85504),  # 15
    (-2.3227, 0.11, None),
    (0.0, 0.2, 1.54617),
    (0.0, 0.16, 1.3786),
    (0.0, 0.22, None),
    (0.0, 6.541, 1.64129),  # 20
    (0.0, 0.3198, 1.507),
    (0.0, 0.000359, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    14: (303.7869, -1.3218e-02, 2.5417e-05, 2.5201e-04),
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
