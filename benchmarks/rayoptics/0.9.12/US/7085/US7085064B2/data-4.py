"""US7085064B2/data-4: wide-angle lens, 4 elements, 1 mm, f/5.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 9.3606
STOP = 8
EPD = 1 / 5.02
HALF_FIELD = 58.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.208, (1.7682, 71.79)),  # 1
    (0.7696, 0.3432, None),
    (0.0, 0.1352, None),
    (0.0, 0.416, (1.52287, 59.89)),
    (0.0, 0.0416, None),  # 5
    (1.765, 0.7072, (1.84666, 23.78)),
    (0.0, 0.104, None),
    (0.0, 0.0312, None),  # 8: stop
    (0.0, 0.5512, (1.72916, 54.68)),
    (-1.324, 0.0208, None),  # 10
    (0.0, 0.0312, None),
    (0.0, 1.0401, (1.494, 75)),
    (0.0, 0.624, None),
    (0.0, 0.0312, None),
    (6.3007, 0.7072, (1.883, 40.76)),  # 15
    (0.0, 0.0104, (1.56384, 60.7)),
    (0.0, 0.416, (1.511, 64.14)),
    (0.0, 0.0088, (1.56384, 60.7)),
    (0.0, 0.0, None),
    (0.0, -0.035197, None),  # 20
]

ELEMENTS = {1: 1, 2: 6}  # number: front surface


def build(table, epd, angle=0.0, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
