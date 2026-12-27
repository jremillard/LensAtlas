"""US12189098B2/example-3: zoom lens, 10 elements, 70 to 150 mm, f/4.12 to 4.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d9, d15, d17, d19
    1: (70.0, 4.12, 8.81, 5.12, 27.7, 2.91, 10.66, 40.43),
    2: (105.54, 4.84, None, 18.76, 14.07, 3.43, 13.75, 36.82),
    3: (150.0, 4.84, None, 29.91, 2.91, 3.86, 27.2, 22.94),
}


def rows(d6, d9, d15, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (133.782, 4.13, (1.497, 81.6)),  # 1
        (-133.782, 0.2, None),
        (35.717, 5.68, (1.497, 81.6)),
        (201.019, 9.86, None),
        (11281.738, 1.2, (1.7495, 35.3)),  # 5
        (56.45, d6, None),
        (-74.976, 0.7, (1.95375, 32.3)),
        (18.809, 1.6, (1.94594, 18)),
        (51.428, d9, None),
        (0.0, 0.65, None),  # 10: stop
        (18.732, 4.48, (1.63854, 55.4)),
        (-41.72, 0.2, None),
        (40.386, 5.67, (1.59282, 68.6)),
        (-16.362, 0.8, (2.0033, 28.3)),
        (-1420.006, d15, None),  # 15
        (-31.427, 0.7, (1.53775, 74.7)),
        (15.859, d17, None),
        (45.758, 3.47, (1.7495, 35.3)),
        (-104.537, d19, None),
        (0.0, 1.2, (1.51633, 64.1)),  # 20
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
