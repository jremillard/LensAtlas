"""US9678412B2/example-7: zoom lens, 19 elements, 22.72 to 16.54 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10070.0
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d13, d17, d21, d28, d38
    1: (22.72, 2.5, 26.54, 6.01, 4.88, 21.67, 14.11, 16.49),
    2: (19.38, 2.5, 30.36, 15.93, 4.22, 12.42, 22.2, 8.4),
    3: (16.54, 2.5, 34.46, 23.31, 5.95, 3.31, 29.58, 1.02),
}


def rows(d13, d17, d21, d28, d38):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (95.96, 3.67, (1.6584, 50.85)),
        (34.32, 17.59, None),
        (0.0, 3.03, (1.6031, 60.69)),
        (51.32, 13.58, None),  # 5
        (-400.44, 8.45, (1.6727, 32.17)),
        (-61.84, 9.44, None),
        (122.58, 3.42, (1.8467, 23.78)),
        (45.96, 19.2, None),
        (185.51, 13.51, (1.5168, 64.2)),  # 10
        (-41.48, 14.57, None),
        (-82.46, 2.17, (1.5638, 60.83)),
        (67.01, d13, None),
        (299.29, 5.84, (1.5182, 58.96)),
        (-41.53, 2.0, None),  # 15
        (-41.67, 1.73, (1.6031, 60.69)),
        (129.34, d17, None),
        (109.72, 4.13, (1.6129, 36.96)),
        (-128.8, 25.42, None),
        (53.18, 4.0, (1.5182, 58.96)),  # 20
        (732.13, d21, None),
        (0.0, 3.28, None),  # 22: stop
        (-73.91, 1.49, (1.497, 81.61)),
        (56.97, 4.51, None),
        (-340.59, 1.52, (1.618, 63.4)),  # 25
        (135.45, 1.27, None),
        (77.76, 4.02, (1.6477, 33.84)),
        (-157.05, d28, None),
        (-157.41, 7.4, (1.497, 81.61)),
        (-31.21, 2.98, None),  # 30
        (-27.91, 2.43, (1.8061, 40.73)),
        (-66.79, 0.2, None),
        (70.05, 8.87, (1.497, 81.61)),
        (-54.3, 0.2, None),
        (2102.87, 2.09, (1.834, 37.35)),  # 35
        (40.47, 3.33, None),
        (50.02, 8.42, (1.497, 81.61)),
        (-96.76, d38, None),
        (88.1, 4.38, (1.497, 81.61)),
        (-212.27, 10.21, None),  # 40
        (0.0, 70.0, (1.5168, 64.2)),
        (0.0, 5.0, None),
        (0.0, 3.0, (1.4875, 70.44)),
        (0.0, 0.5, None),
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
    # From surface 40, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(build(table, focal / f_number, 0.0)).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[39:-1])
    )
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
