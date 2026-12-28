"""US9690083B2/table-13: zoom lens, 14 elements, 15.45 to 44 mm, f/2.9 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d16, d27
    1: (15.45, 2.9, 17.5, 2.6, 7.3, 6.83, 4.902166),
    2: (26.0, 3.0, 10.2, 9.43, 5.38, 1.92, 4.904255),
    3: (44.0, 3.0, 5.9, 13.89, 1.57, 1.27, 4.899972),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.338, 1.2, (1.8081, 22.8)),  # 1
        (24.99, 6.4, (1.497, 81.6)),
        (690.628, 3.85, None),
        (23.872, 3.9, (1.497, 81.6)),
        (262.419, d5, None),  # 5
        (-238.384, 0.9, (1.816, 46.6)),
        (16.865, 0.65, None),
        (-398.851, 1.0, (1.7725, 49.6)),
        (7.67, 2.45, (1.84666, 23.8)),
        (93.036, 0.65, None),  # 10
        (-17.081, 0.9, (1.816, 46.6)),
        (54.165, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (53.348, 2.6, (1.6516, 58.5)),
        (-9.54, 0.9, (1.90366, 31.3)),  # 15
        (-18.782, d16, None),
        (11.929, 3.7, (1.603, 65.5)),
        (24.914, 0.25, None),
        (9.037, 3.5, (1.497, 81.6)),
        (69.302, 1.0, (1.8061, 33.3)),  # 20
        (7.737, 0.55, None),
        (13.341, 3.1, (1.83481, 42.7)),
        (-20.699, 1.0, None),
        (-9.383, 1.45, (1.762, 40.1)),
        (-21.077, 7.0, None),  # 25
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d27, None),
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
