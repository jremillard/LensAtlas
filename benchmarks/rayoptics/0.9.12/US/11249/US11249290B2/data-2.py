"""US11249290B2/data-2: zoom lens, 11 elements, 13.93 to 48.5 mm, f/5.6 to 6.3. RayOptics 0.9.12.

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
    1: (13.93, 5.6, 12.15, 0.79, 11.2, 9.5, 2.4),
    2: (48.5, 6.3, 3.54, 11.23, 0.75, 3.0, 8.9),
}


def rows(d5, d10, d16, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.951, 1.29, (1.60311, 60.6)),  # 1
        (536.562, 0.15, None),
        (11.186, 0.45, (1.85478, 24.8)),
        (8.281, 1.34, (1.48749, 70.2)),
        (16.788, d5, None),  # 5
        (36.096, 0.4, (1.83481, 42.7)),
        (13.545, 0.79, None),
        (-12.399, 0.4, (1.83481, 42.7)),
        (14.872, 1.04, (1.95906, 17.5)),
        (309.176, d10, None),  # 10
        (0.0, 0.2, None),  # 11: stop
        (13.225, 1.99, (1.48749, 70.2)),
        (-5.018, 0.4, (1.91082, 35.3)),
        (-10.057, 0.23, None),
        (85.124, 1.14, (1.48749, 70.2)),  # 15
        (-10.61, d16, None),
        (-49.493, 1.18, (1.62588, 35.7)),
        (-7.924, 1.43, None),
        (-5.636, 0.4, (1.7725, 49.6)),
        (58.472, d20, None),  # 20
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
