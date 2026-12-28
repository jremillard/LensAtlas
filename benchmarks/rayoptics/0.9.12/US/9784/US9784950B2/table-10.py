"""US9784950B2/table-10: zoom lens, 14 elements, 15.45 to 43.65 mm, f/2.9. RayOptics 0.9.12.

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
    1: (15.45, 2.9, 17.7, 2.5, 8.22, 7.69, 2.752961),
    2: (26.0, 2.9, 10.4, 10.57, 5.81, 2.03, 2.754657),
    3: (43.65, 2.9, 6.1, 15.57, 1.6, 1.25, 2.751736),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.763, 1.2, (1.8081, 22.8)),  # 1
        (25.198, 4.2, (1.497, 81.6)),
        (353.696, 4.01, None),
        (24.078, 3.3, (1.48749, 70.2)),
        (228.251, d5, None),  # 5
        (-135.163, 0.9, (1.72916, 54.7)),
        (17.044, 1.05, None),
        (-22.735, 1.0, (1.72916, 54.7)),
        (12.022, 0.99, None),
        (12.871, 2.2, (1.84666, 23.8)),  # 10
        (72.878, 0.9, (1.72916, 54.7)),
        (22.207, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (44.133, 2.5, (1.60311, 60.7)),
        (-9.565, 0.9, (1.85026, 32.3)),  # 15
        (-18.402, d16, None),
        (9.641, 2.1, (1.618, 63.4)),
        (-131.855, 0.1, None),
        (16.114, 3.11, (1.43875, 95)),
        (-16.498, 1.0, (1.816, 46.6)),  # 20
        (10.994, 3.41, None),
        (17.765, 3.5, (1.6968, 55.5)),
        (-21.194, 0.99, None),
        (-8.164, 0.95, (1.834, 37.2)),
        (-16.837, 7.57, None),  # 25
        (0.0, 1.2, (1.51633, 64.1)),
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
