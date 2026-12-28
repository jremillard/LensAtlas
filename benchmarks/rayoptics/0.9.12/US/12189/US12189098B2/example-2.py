"""US12189098B2/example-2: zoom lens, 10 elements, 66 to 173 mm, f/4.12 to 4.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d9, d15, d17, d19
    1: (66.0, 4.12, 9.13, 1.66, 34.58, 19.12, 12.57, 19.19),
    2: (109.71, 4.84, 5.46, 19.08, 17.16, 21.46, 16.3, 13.12),
    3: (173.0, 4.84, 3.44, 33.33, 2.91, 19.82, 22.9, 8.15),
}


def rows(d6, d9, d15, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (187.144, 3.1, (1.497, 81.6)),  # 1
        (-187.144, 0.2, None),
        (37.843, 5.37, (1.59522, 67.7)),
        (224.478, 12.32, None),
        (-5366.802, 1.2, (2.001, 29.1)),  # 5
        (61.733, d6, None),
        (-182.674, 0.7, (1.883, 40.8)),
        (19.525, 1.77, (1.94594, 18)),
        (40.864, d9, None),
        (33.896, 3.93, (1.62299, 58.2)),  # 10
        (-50.266, 0.2, None),
        (38.215, 3.9, (1.59522, 67.7)),
        (-33.355, 0.8, (2.00069, 25.5)),
        (520.525, 0.71, None),
        (0.0, d15, None),  # 15: stop
        (-33.703, 0.7, (1.59282, 68.6)),
        (18.434, d17, None),
        (56.45, 4.14, (1.95375, 32.3)),
        (-55.914, d19, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
