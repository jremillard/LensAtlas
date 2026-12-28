"""US8913328B2/table-1: zoom lens, 17 elements, 15.45 to 43.64 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d10, d15, d20, d36
    1: (15.45, 2.9, 17.5, 1.2, 11.44, 7.72, 0.525082),
    2: (26.0, 2.9, 10.2, 11.63, 7.73, 1.0, 0.525844),
    3: (43.64, 2.9, 6.0, 17.64, 1.6, 1.12, 0.528713),
}


def rows(d10, d15, d20, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-93.915, 1.0, (1.61659, 36.6)),  # 1
        (37.787, 1.42, None),
        (47.037, 3.8, (1.497, 81.6)),
        (-312.628, 0.1, None),
        (51.134, 3.61, (1.497, 81.6)),  # 5
        (-86.241, 5.43, None),
        (26.081, 0.8, (1.51742, 52.4)),
        (23.494, 0.36, None),
        (26.04, 3.54, (1.48749, 70.4)),
        (-620.236, d10, None),  # 10
        (-64.7, 1.0, (1.7725, 49.6)),
        (8.023, 1.66, (1.84666, 23.8)),
        (22.294, 0.83, None),
        (-29.302, 0.8, (1.8042, 46.5)),
        (51.853, d15, None),  # 15
        (-32.988, 1.39, (1.72916, 54.7)),
        (-24.078, 0.1, None),
        (29.622, 2.42, (1.497, 81.6)),
        (-13.66, 0.8, (1.834, 37.3)),
        (-25.664, d20, None),  # 20
        (0.0, 0.24, None),  # 21: stop
        (13.166, 1.61, (1.497, 81.6)),
        (100.405, 0.1, None),
        (6.963, 2.46, (1.618, 63.4)),
        (28.602, 0.9, (1.60342, 38)),  # 25
        (5.053, 3.1, None),
        (31.764, 1.65, (1.7847, 26.1)),
        (-17.827, 0.66, None),
        (-9.799, 0.8, (1.8061, 33.3)),
        (15.117, 0.1, None),  # 30
        (11.436, 2.31, (1.48749, 70.4)),
        (-17.036, 8.05, None),
        (0.0, 0.55, (1.51633, 64.1)),
        (0.0, 2.02, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 35
        (0.0, d36, None),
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
