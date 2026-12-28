"""US9678412B2/example-4: zoom lens, 17 elements, 23.71 to 17.14 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10260.0
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d9, d13, d17, d24, d34
    1: (23.71, 2.5, 25.54, 31.81, 6.94, 15.44, 23.59, 10.92),
    2: (20.15, 2.5, 29.33, 28.73, 16.48, 8.99, 29.15, 5.36),
    3: (17.14, 2.5, 33.43, 20.6, 30.74, 2.85, 34.11, 0.4),
}


def rows(d9, d13, d17, d24, d34):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (73.04, 3.49, (1.7234, 37.99)),
        (35.59, 14.93, None),
        (268.21, 2.84, (1.7015, 41.15)),
        (51.93, 20.55, None),  # 5
        (266.61, 9.15, (1.6129, 36.96)),
        (-69.18, 0.68, None),
        (303.32, 2.82, (1.8467, 23.78)),
        (70.31, d9, None),
        (4120.14, 7.83, (1.5168, 64.2)),  # 10
        (-45.38, 0.23, None),
        (-63.82, 2.43, (1.6031, 60.69)),
        (79.68, d13, None),
        (-991.16, 5.84, (1.5168, 64.2)),
        (-56.89, 18.77, None),  # 15
        (45.82, 5.35, (1.6385, 55.45)),
        (5260.67, d17, None),
        (-133.56, 1.38, (1.437, 95.1)),
        (25.59, 8.02, None),
        (-49.49, 1.48, (1.437, 95.1)),  # 20
        (342.04, 0.4, None),
        (48.92, 4.19, (1.7408, 27.76)),
        (610.68, 11.99, None),
        (0.0, d24, None),  # 24: stop
        (-557.08, 6.8, (1.4875, 70.44)),  # 25
        (-30.2, 2.63, None),
        (-27.51, 1.86, (1.8061, 40.73)),
        (222.05, 0.32, None),
        (71.89, 8.51, (1.497, 81.61)),
        (-41.77, 0.2, None),  # 30
        (100.01, 1.92, (1.8061, 33.27)),
        (40.14, 3.28, None),
        (51.24, 8.84, (1.497, 81.61)),
        (-82.7, d34, None),
        (84.59, 5.52, (1.497, 81.61)),  # 35
        (-127.73, 10.5, None),
        (0.0, 70.0, (1.5168, 64.2)),
        (0.0, 5.0, None),
        (0.0, 3.0, (1.4875, 70.44)),
        (0.0, 0.5, None),  # 40
    ]


def build(table, epd, angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 36, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(build(table, focal / f_number, 0.0)).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[35:-1])
    )
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
