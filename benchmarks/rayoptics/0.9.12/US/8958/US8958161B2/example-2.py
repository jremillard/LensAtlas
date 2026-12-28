"""US8958161B2/example-2: zoom lens, 19 elements, 53.5 to 105.6 mm, f/2.04 to 2.8. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d18, d20, d32
    1: (53.5, 2.04, 13.75, 7.23, 27.36, 2.87, 14.46, 2.46),
    2: (77.3, 2.4, 9.6, 22.06, 13.04, 2.77, 5.17, 11.34),
    3: (105.6, 2.8, 7.05, 32.73, 1.61, 0.97, 1.03, 18.04),
}


def rows(d5, d14, d18, d20, d32):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (140.647, 9.31, (1.487, 70.2)),  # 1
        (-118.4, 3.23, (1.723, 37.9)),
        (-205.316, 0.29, None),
        (63.924, 5.16, (1.487, 70.2)),
        (91.543, d5, None),  # 5
        (39.391, 5.93, (1.487, 70.2)),
        (23.997, 3.72, None),
        (56.006, 3.1, (1.487, 70.2)),
        (32.162, 5.88, None),
        (-105.22, 1.54, (1.487, 70.2)),  # 10
        (26.905, 4.47, (1.785, 44.2)),
        (118.493, 1.81, None),
        (-72.147, 1.39, (1.772, 49.6)),
        (-298.318, d14, None),
        (0.0, 4.85, None),  # 15: stop
        (-25.226, 1.65, (1.698, 30.1)),
        (119.876, 6.01, (1.729, 54.6)),
        (-41.881, d18, None),
        (-130.062, 3.89, (1.808, 22.7)),
        (-46.278, d20, None),  # 20
        (36.691, 6.27, (1.808, 22.7)),
        (114.965, 1.51, None),
        (-4112.167, 9.2, (1.729, 54.6)),
        (-112.067, 2.44, None),
        (-239.84, 2.42, (1.805, 25.4)),  # 25
        (21.602, 8.62, (1.603, 60.6)),
        (-85.738, 1.42, None),
        (-39.819, 1.77, (1.806, 33.2)),
        (40.761, 6.96, (1.487, 70.2)),
        (-57.571, 4.92, None),  # 30
        (-251.923, 2.88, (1.497, 81.5)),
        (-101.121, d32, None),
        (79.129, 5.52, (1.805, 25.4)),
        (-218.787, 3.84, None),
        (0.0, 1.5, None),  # 35
        (0.0, 28.0, (1.516, 64.1)),
        (0.0, 7.82, (1.516, 64.1)),
        (0.0, 2.04, None),
        (0.0, 19.5, (1.805, 25.4)),
        (0.0, 3.1, None),  # 40
        (0.0, 1.32, (1.516, 64.1)),
        (0.0, 2.08, None),
        (0.0, 0.7, (1.516, 64.1)),
        (0.0, 1.24, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
