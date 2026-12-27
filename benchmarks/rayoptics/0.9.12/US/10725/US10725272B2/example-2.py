"""US10725272B2/example-2: zoom lens, 13 elements, 71.4 to 294 mm, f/4.7 to 6.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d12, d23
    1: (71.4, 4.7, 11.42, 3.0, 29.124, 9.294, 38.523827),
    2: (105.0, 4.74, None, 27.419, 23.882, 10.871, 39.122539),
    3: (294.0, 6.44, None, 53.254, 2.0, 15.165, 64.520435),
}


def rows(d5, d10, d12, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (84.0136, 6.369, (1.5168, 63.88)),  # 1
        (-569.5201, 0.287, None),
        (111.7962, 1.5, (1.62004, 36.4)),
        (36.8295, 8.708, (1.5168, 63.88)),
        (239.6437, d5, None),  # 5
        (-196.3998, 1.0, (1.6968, 55.52)),
        (17.825, 4.472, (1.80518, 25.45)),
        (63.8758, 2.22, None),
        (-50.155, 1.0, (1.801, 34.92)),
        (107.3132, d10, None),  # 10
        (98.4276, 3.799, (1.5168, 63.88)),
        (-44.7987, d12, None),
        (33.5689, 5.221, (1.48749, 70.31)),
        (-34.6171, 1.0, (1.7552, 27.57)),
        (-464.1612, 1.88, None),  # 15
        (0.0, 31.253, None),  # 16: stop
        (-215.7008, 3.558, (1.8061, 40.97)),
        (-18.9067, 1.0, (1.6968, 55.52)),
        (29.6933, 2.0, None),
        (25.4517, 4.902, (1.51742, 52.2)),  # 20
        (-34.1288, 6.212, None),
        (-19.1689, 1.0, (1.7725, 49.62)),
        (-46.3649, d23, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
