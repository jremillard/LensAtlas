"""US11249290B2/data-3: zoom lens, 12 elements, 13.93 to 69 mm, f/5.6 to 6.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d20
    1: (13.93, 5.6, 12.15, 1.12, 13.65, 9.5, 1.81),
    2: (69.0, 6.6, 2.49, 14.02, 0.75, 3.0, 8.31),
}


def rows(d5, d10, d16, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.696, 1.48, (1.60311, 60.6)),  # 1
        (-582.068, 0.15, None),
        (12.233, 0.45, (1.85478, 24.8)),
        (9.27, 1.71, (1.497, 81.5)),
        (19.153, d5, None),  # 5
        (343.667, 0.4, (1.83481, 42.7)),
        (20.802, 0.62, None),
        (-17.856, 0.4, (1.83481, 42.7)),
        (9.575, 1.09, (1.95906, 17.5)),
        (29.084, d10, None),  # 10
        (0.0, 0.2, None),  # 11: stop
        (28.013, 2.2, (1.48749, 70.2)),
        (-4.516, 0.4, (1.91082, 35.3)),
        (-8.505, 1.38, None),
        (40.584, 1.36, (1.48749, 70.2)),  # 15
        (-9.242, d16, None),
        (-12.013, 1.01, (1.72825, 28.5)),
        (-6.23, 1.28, None),
        (-4.709, 0.4, (1.7725, 49.6)),
        (44.234, d20, None),  # 20
        (-101.818, 1.09, (1.48749, 70.2)),
        (-11.566, 1.0, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.5, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
