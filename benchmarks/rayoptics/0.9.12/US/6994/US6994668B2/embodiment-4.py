"""US6994668B2/embodiment-4: wide-angle lens, 6 elements, 1.742 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 15.0
STOP = 6
EPD = 1.742 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 67.015

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.576, (1.88299, 44.4)),  # 1
    (0.998, 0.353, None),
    (4.671, 0.431, (1.80609, 40.9)),
    (1.353, 1.083, (1.80518, 25.4)),
    (2035810.0, 0.0, None),  # 5
    (0.0, 0.05, None),  # 6: stop
    (-1964729.0, 1.088, (1.713, 53.9)),
    (-1.763, 0.1, None),
    (360.974, 1.2, (1.713, 53.9)),
    (-1.25, 0.5, (1.84665, 23.8)),  # 10
    (-3.407, 0.739, None),
    (0.0, 0.81, (1.5168, 64.2)),
    (0.0, 0.035, None),
    (0.0, 3.7, (1.55919, 53.9)),
    (0.0, 0.2, (1.5168, 64.2)),  # 15
    (0.0, -0.003039, None),
]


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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(build(0.0)).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))
