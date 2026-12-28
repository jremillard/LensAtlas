"""US9696530B2/table-25: zoom lens, 15 elements, 15.3 to 45 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d18, d29
    1: (15.3, 2.9, 18.5, 1.4, 14.621, 3.75, 0.997218),
    2: (28.0, 2.8, 9.8, 8.516, 8.515, 2.741, 0.996883),
    3: (45.0, 2.9, 6.1, 11.329, 0.951, 7.492, 0.997449),
}


def rows(d7, d14, d18, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.545, 1.0, (1.79329, 40)),  # 1
        (19.309, 3.741, (1.497, 81.6)),
        (47.301, 0.2, None),
        (24.453, 4.364, (1.48749, 70.2)),
        (-157.601, 4.0, None),  # 5
        (27.032, 2.472, (1.497, 81.6)),
        (183.99, d7, None),
        (-45.921, 0.8, (1.79997, 45.9)),
        (11.926, 1.712, None),
        (-22.08, 0.8, (1.48749, 70.2)),  # 10
        (12.377, 1.561, (1.84666, 23.8)),
        (65.015, 0.582, None),
        (-81.903, 0.75, (1.72916, 54.7)),
        (-104.252, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (35.215, 2.511, (1.65001, 50)),
        (-10.052, 0.75, (1.80518, 25.4)),
        (-24.379, d18, None),
        (29.59, 1.216, (1.7725, 49.6)),
        (86.693, 0.25, None),  # 20
        (7.911, 2.85, (1.497, 81.6)),
        (23617.035, 0.75, (1.65844, 50.9)),
        (9.426, 5.844, None),
        (26.72, 1.85, (1.60562, 43.7)),
        (-11.774, 1.091, None),  # 25
        (-7.533, 0.8, (1.801, 35)),
        (-26.898, 8.2, None),
        (0.0, 1.05, (1.51633, 64.1)),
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
