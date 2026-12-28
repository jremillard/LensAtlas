"""US7903343B2/example-4: zoom lens, 7 elements, 26.25 to 8.75 mm, f/6.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1

POSITIONS = {  # focal length, F-number, half field, d1, d4, d9, d10, d13
    1: (26.25, 6.16, 22.0, 21.8, 26.66, 8.05, 3.75, -5.922816),
    2: (8.75, 6.16, 33.0, 16.6, 0.7, 13.32, 36.81, -18.289283),
}

CONICS = {8: -7.0, 9: -7.0}  # by surface


def rows(d1, d4, d9, d10, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, d1, None),  # 1: stop
        (298.473, 1.3, (1.80518, 25.3)),
        (36.0, 6.4, (1.6223, 53.1)),
        (-30.5, d4, None),
        (48.566, 1.7, (1.80518, 25.3)),  # 5
        (25.0, 9.8, (1.62041, 60.1)),
        (-80.0, 0.3, None),
        (50.0, 4.7, (1.6935, 53.4)),
        (-91.1, d9, None),
        (0.0, d10, None),  # 10
        (-31.44, 3.9, (1.80384, 33.9)),
        (-16.0, 1.2, (1.62041, 60.1)),
        (31.44, d13, None),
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
        if number in CONICS:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=CONICS[number])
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
