"""US8582212B2/example-1-2: zoom lens, 13 elements, 40.8 to 147.004 mm, f/4.08 to 5.91. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d20, d24
    1: (40.8, 4.08, 15.395, 1.2, 15.853, 9.224, 19.513),
    2: (77.523, 4.56, None, 33.64, 6.439, 9.389, 25.195),
    3: (147.004, 5.91, None, 54.683, 2.1, 2.516, 45.993),
}


def rows(d3, d8, d20, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (88.502, 5.1, (1.51633, 64.14)),  # 1
        (-69.916, 2.1, (1.80518, 25.42)),
        (-130.441, d3, None),
        (89.512, 1.5, (1.72916, 54.68)),
        (15.466, 2.65, (1.8081, 22.76)),  # 5
        (30.504, 2.01, None),
        (-30.352, 1.02, (1.7725, 49.6)),
        (-327.681, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (34.76, 2.468, (1.497, 81.54)),  # 10
        (-83.968, 0.2, None),
        (23.409, 3.514, (1.48749, 70.23)),
        (-38.261, 1.15, (1.90366, 31.32)),
        (197.372, 12.654, None),
        (-94.069, 0.98, (1.72342, 37.95)),  # 15
        (24.369, 1.644, None),
        (61.32, 2.598, (1.60311, 60.64)),
        (-39.599, 0.2, None),
        (26.2, 2.689, (1.7725, 49.6)),
        (-284.03, d20, None),  # 20
        (-40.239, 1.68, (1.6727, 32.1)),
        (-24.829, 5.0, None),
        (-22.056, 1.0, (1.741, 52.64)),
        (153.489, d24, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 25
        (0.0, 0.8, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
