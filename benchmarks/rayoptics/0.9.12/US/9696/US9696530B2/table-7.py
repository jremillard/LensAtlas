"""US9696530B2/table-7: zoom lens, 15 elements, 15.28 to 44 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d18, d29
    1: (15.28, 2.9, 18.6, 1.4, 14.337, 3.709, 1.109261),
    2: (28.0, 2.8, 9.9, 8.422, 8.246, 2.779, 1.109637),
    3: (44.0, 2.9, 6.3, 11.071, 1.145, 7.231, 1.110803),
}


def rows(d7, d14, d18, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.19, 1.0, (1.81369, 42.5)),  # 1
        (18.894, 3.159, (1.48749, 70.2)),
        (43.258, 0.2, None),
        (24.108, 3.694, (1.497, 81.6)),
        (-256.528, 4.0, None),  # 5
        (23.152, 2.894, (1.497, 81.6)),
        (-10615.414, d7, None),
        (-49.322, 0.8, (1.79942, 45.1)),
        (11.348, 1.712, None),
        (-24.186, 0.8, (1.48749, 70.2)),  # 10
        (12.18, 1.561, (1.84666, 23.8)),
        (73.129, 0.582, None),
        (-71.785, 0.75, (1.72916, 54.7)),
        (-126.616, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (36.386, 2.511, (1.65004, 51.5)),
        (-10.172, 0.75, (1.80518, 25.4)),
        (-23.529, d18, None),
        (29.464, 1.216, (1.7725, 49.6)),
        (86.359, 0.25, None),  # 20
        (7.957, 2.85, (1.497, 81.6)),
        (-1525.334, 0.75, (1.65844, 50.9)),
        (9.403, 6.14, None),
        (28.81, 1.85, (1.60562, 43.7)),
        (-11.809, 1.091, None),  # 25
        (-7.616, 0.8, (1.801, 35)),
        (-28.853, 8.2, None),
        (0.0, 1.05, (1.51633, 64.1)),
        (0.0, d29, None),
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
