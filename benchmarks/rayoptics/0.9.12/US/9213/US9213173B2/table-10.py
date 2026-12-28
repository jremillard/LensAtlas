"""US9213173B2/table-10: zoom lens, 14 elements, 82.4 to 156 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d25
    1: (82.4, 4.6, 18.8, 71.75, 5.0, 32.88, 94.924764),
    2: (105.0, 4.6, 14.8, 41.64, 9.72, 28.16, 99.62603),
    3: (156.0, 4.6, 10.0, 7.02, 19.73, 18.15, 109.645152),
}


def rows(d6, d14, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (106.208, 2.5, (1.6968, 55.5)),  # 1
        (46.14, 8.99, None),
        (-1818.168, 2.5, (1.6968, 55.5)),
        (133.948, 0.2, None),
        (58.265, 5.25, (1.80518, 25.4)),  # 5
        (96.187, d6, None),
        (100.538, 7.83, (1.741, 52.7)),
        (-53.696, 2.0, (1.8061, 33.3)),
        (-239.97, 0.11, None),
        (89.314, 3.5, (1.6968, 55.5)),  # 10
        (119.038, 1.85, None),
        (60.103, 2.2, (1.56732, 42.8)),
        (24.931, 11.1, (1.497, 81.6)),
        (907.113, d14, None),
        (0.0, 2.4, None),  # 15: stop
        (-94.582, 3.92, (1.84666, 23.8)),
        (-47.023, 2.0, (1.51823, 59)),
        (59.325, 3.0, None),
        (-125.0, 2.0, (1.48749, 70.2)),
        (125.0, d20, None),  # 20
        (-160.204, 4.7, (1.497, 81.6)),
        (-49.856, 0.1, None),
        (76.802, 8.0, (1.48749, 70.2)),
        (-50.609, 2.0, (1.8061, 40.9)),
        (-212.723, d25, None),  # 25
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
