"""US7889439B2/table-4: zoom lens, 13 elements, 30 to 107.09 mm, f/4.21 to 5.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23, d29
    1: (30.0, 4.21, 15.97, 2.8, 17.4541, 15.7213, 0.484692),
    2: (71.4999, 5.04, 6.54, 21.7359, 7.0722, 22.5407, 0.482277),
    3: (107.09, 5.68, 4.4, 26.5682, 1.5, 27.9069, 0.480365),
}


def rows(d5, d10, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (240.045, 0.95, (1.834, 37.16)),  # 1
        (57.2707, 3.0, (1.49782, 82.52)),
        (-78.081, 4.96, None),
        (45.8457, 3.39, (1.49782, 82.52)),
        (2463.4485, d5, None),  # 5
        (-51.4985, 1.78, (1.84666, 23.78)),
        (-17.8534, 0.8, (1.56384, 60.66)),
        (28.7811, 1.5, None),
        (-16.9251, 0.8, (1.62041, 60.29)),
        (-301.4407, d10, None),  # 10
        (0.0, 0.5, None),  # 11: stop
        (-401.0383, 1.66, (1.497, 81.54)),
        (-35.3632, 0.1, None),
        (25.0498, 3.08, (1.603, 65.44)),
        (-15.7224, 0.8, (1.80384, 33.89)),  # 15
        (203.8341, 0.33, None),
        (17.4417, 2.36, (1.618, 63.33)),
        (-126.1678, 9.45, None),
        (-130.2123, 0.8, (1.83481, 42.71)),
        (8.3229, 3.1, (1.62004, 36.26)),  # 20
        (-21.328, 2.5, None),
        (-10.0516, 1.2, (1.788, 47.37)),
        (-17.1063, d23, None),
        (0.0, 1.0, (1.5168, 64.12)),
        (0.0, 1.5, None),  # 25
        (0.0, 1.87, (1.5168, 64.12)),
        (0.0, 0.4, None),
        (0.0, 0.7, (1.5168, 64.12)),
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
