"""US12270973B2/embodiment-5: wide-angle lens, 7 elements, 3.372 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 5000.0
STOP = 5
EPD = 3.372 / 1.64
HALF_FIELD = 56.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.27766441, 1.0, (1.755, 52.32)),  # 1
    (2.780513503, 1.765, None),
    (10.75533883, 2.73, (1.946, 17.94)),
    (9.31556236, 0.186, None),
    (0.0, 0.126, None),  # 5: stop
    (-83.60961683, 5.0, (1.593, 68.34)),
    (-5.559945453, 0.06, None),
    (14.44205201, 2.054, (1.835, 42.73)),
    (-21.86548937, 1.042, None),
    (11.3032067, 1.162, (1.946, 17.94)),  # 10
    (4.793413705, 0.001, None),
    (4.793413705, 2.649, (1.593, 68.34)),
    (50.0, 0.05, None),
    (11.12341076, 1.998, (1.835, 42.73)),
    (20.59448122, 0.353, None),  # 15
    (0.0, 0.55, (1.517, 64.17)),
    (0.0, 2.45, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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
