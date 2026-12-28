"""US12189098B2/example-1: zoom lens, 12 elements, 49.29 to 147.49 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d20, d22
    1: (49.29, 4.12, 12.4, 1.99, 34.58, 16.1, 25.2),
    2: (88.26, 4.12, 6.82, 19.31, 17.26, 10.27, 31.03),
    3: (147.49, 4.12, 4.05, 33.49, 3.08, 24.03, 17.27),
}


def rows(d6, d11, d20, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (143.242, 4.0, (1.497, 81.6)),  # 1
        (-143.242, 0.2, None),
        (43.357, 4.5, (1.497, 81.6)),
        (202.735, 10.42, None),
        (572.578, 1.2, (1.76182, 26.5)),  # 5
        (79.39, d6, None),
        (62.416, 0.8, (1.5168, 64.2)),
        (26.127, 2.25, None),
        (-37.802, 0.7, (1.83481, 42.7)),
        (37.23, 1.5, (1.94594, 18)),  # 10
        (224.375, d11, None),
        (0.0, 0.75, None),  # 12: stop
        (43.472, 3.3, (1.6968, 55.5)),
        (-58.067, 0.2, None),
        (21.339, 5.8, (1.62041, 60.3)),  # 15
        (-43.365, 0.8, (1.92286, 18.9)),
        (47.508, 3.75, None),
        (30.401, 4.7, (1.92286, 18.9)),
        (-22.57, 0.7, (1.90366, 31.3)),
        (14.836, d20, None),  # 20
        (33.444, 2.7, (1.48749, 70.2)),
        (0.0, d22, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 22, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
