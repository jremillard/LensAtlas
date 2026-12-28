"""US9798122B2/table-1: zoom lens, 19 elements, 72.06 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d7, d15, d20, d22, d35
    1: (72.06, 2.9, 17.2, 3.3, 27.09, 8.58, 31.73, 48.25447),
    2: (100.0, 2.9, 12.2, 20.97, 21.74, 10.89, 17.09, 48.2601),
    3: (194.0, 2.9, 6.2, 43.94, 4.0, 20.96, 1.8, 48.260977),
}


def rows(d7, d15, d20, d22, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (298.927, 2.3, (1.834, 37.2)),  # 1
        (83.202, 8.48, (1.497, 81.6)),
        (314.408, 0.5, None),
        (99.969, 11.13, (1.43875, 95)),
        (-278.717, 0.2, None),  # 5
        (86.058, 7.57, (1.59522, 67.7)),
        (338.946, d7, None),
        (-820.899, 4.99, (1.90366, 31.3)),
        (-59.351, 1.2, (1.816, 46.6)),
        (58.207, 4.98, None),  # 10
        (-125.863, 1.33, (1.59522, 67.7)),
        (47.206, 6.16, (1.80518, 25.5)),
        (-316.015, 2.47, None),
        (-63.999, 1.1, (1.83481, 42.7)),
        (217.234, d15, None),  # 15
        (182.634, 5.83, (1.804, 46.6)),
        (-66.021, 0.2, None),
        (-195.611, 5.35, (1.497, 81.6)),
        (-46.988, 1.3, (1.84666, 23.8)),
        (-96.235, d20, None),  # 20
        (-56.165, 1.4, (1.6134, 44.3)),
        (-102.414, d22, None),
        (0.0, 1.2, None),  # 23: stop
        (35.843, 8.25, (1.59522, 67.7)),
        (-1114.899, 2.65, None),  # 25
        (33.094, 4.97, (1.43875, 95)),
        (101.917, 1.75, None),
        (-407.374, 1.3, (1.7859, 44.2)),
        (32.342, 14.77, None),
        (84.103, 5.95, (1.59522, 67.7)),  # 30
        (-84.103, 11.77, None),
        (-29.143, 1.3, (1.816, 46.6)),
        (-108.062, 0.2, None),
        (-341.779, 3.47, (1.90366, 31.3)),
        (-67.612, d35, None),  # 35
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
