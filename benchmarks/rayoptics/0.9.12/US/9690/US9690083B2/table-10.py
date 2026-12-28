"""US9690083B2/table-10: zoom lens, 14 elements, 15.45 to 44.3 mm, f/2.9. RayOptics 0.9.12.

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
    1: (15.45, 2.9, 17.6, 2.5, 8.62, 8.69, 5.634305),
    2: (26.0, 2.9, 10.2, 10.38, 7.76, 1.66, 5.635782),
    3: (44.3, 2.9, 5.9, 15.92, 1.37, 2.52, 5.628962),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.72, 1.2, (1.8081, 22.8)),  # 1
        (24.725, 5.05, (1.497, 81.6)),
        (179.826, 4.39, None),
        (28.313, 3.65, (1.497, 81.6)),
        (444.801, d5, None),  # 5
        (-98.737, 0.9, (1.816, 46.6)),
        (18.393, 1.0, None),
        (-20.217, 1.0, (1.7725, 49.6)),
        (13.949, 2.45, (1.84666, 23.8)),
        (-39.218, 0.25, None),  # 10
        (-37.21, 0.9, (1.816, 46.6)),
        (181.034, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (146.637, 2.65, (1.72916, 54.7)),
        (-11.736, 0.9, (1.90366, 31.3)),  # 15
        (-38.854, d16, None),
        (10.93, 6.15, (1.64, 60.1)),
        (1982.179, 0.55, None),
        (8.701, 3.5, (1.43875, 95)),
        (-14.272, 1.0, (1.79952, 42.2)),  # 20
        (7.865, 0.5, None),
        (13.856, 3.75, (1.816, 46.6)),
        (-23.057, 0.75, None),
        (-8.568, 1.0, (1.72916, 54.7)),
        (-19.384, 5.0, None),  # 25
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
