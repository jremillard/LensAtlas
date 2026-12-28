"""US9690083B2/table-16: zoom lens, 14 elements, 15.45 to 44.55 mm, f/2.9 to 3.5. RayOptics 0.9.12.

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
    1: (15.45, 2.9, 17.7, 2.5, 5.31, 9.59, 2.733919),
    2: (26.0, 3.4, 10.3, 9.56, 5.36, 2.49, 2.729479),
    3: (44.55, 3.5, 5.9, 14.67, 1.4, 1.33, 2.731982),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.808, 1.2, (1.8081, 22.8)),  # 1
        (21.433, 6.1, (1.497, 81.6)),
        (279.429, 4.42, None),
        (28.951, 3.2, (1.497, 81.6)),
        (199.646, d5, None),  # 5
        (0.0, 0.9, (1.816, 46.6)),
        (17.532, 0.7, None),
        (-21.241, 1.0, (1.7725, 49.6)),
        (10.612, 2.45, (1.84666, 23.8)),
        (-139.01, 0.8, None),  # 10
        (-32.989, 0.9, (1.816, 46.6)),
        (74.911, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (175.856, 2.65, (1.762, 40.1)),
        (-9.259, 0.9, (1.85026, 32.3)),  # 15
        (-37.092, d16, None),
        (10.392, 4.35, (1.62041, 60.3)),
        (344.176, 0.1, None),
        (9.997, 3.5, (1.497, 81.6)),
        (-16.204, 1.0, (1.79952, 42.2)),  # 20
        (7.766, 0.45, None),
        (12.117, 4.55, (1.83481, 42.7)),
        (-18.232, 0.7, None),
        (-8.477, 4.55, (1.80518, 25.4)),
        (-22.81, 7.43, None),  # 25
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
