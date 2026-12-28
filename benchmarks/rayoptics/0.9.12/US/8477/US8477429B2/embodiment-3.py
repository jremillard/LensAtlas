"""US8477429B2/embodiment-3: zoom lens, 21 elements, 9.5 to 185.25 mm, f/1.85 to 2.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d7, d15, d18
    1: (9.5, 1.85, 30.07, 0.65, 53.75, 5.1),
    2: (38.85, 1.8, 8.06, 35.96, 13.38, 10.15),
    3: (185.25, 2.85, 1.7, 52.03, 6.32, 1.15),
}


def rows(d7, d15, d18):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (600.261, 2.2, (1.7552, 27.5)),  # 1
        (81.461, 11.42, (1.497, 81.6)),
        (-290.956, 7.63, None),
        (86.701, 7.86, (1.62041, 60.3)),
        (3044.71, 0.15, None),  # 5
        (66.016, 6.01, (1.72916, 54.7)),
        (145.708, d7, None),
        (111.445, 0.8, (1.883, 40.8)),
        (16.812, 4.65, None),
        (-47.842, 0.7, (1.816, 46.6)),  # 10
        (33.779, 2.24, None),
        (28.944, 5.2, (1.80518, 25.4)),
        (-29.192, 0.54, None),
        (-24.664, 0.7, (1.788, 47.4)),
        (132.572, d15, None),  # 15
        (-28.806, 0.75, (1.7432, 49.3)),
        (37.218, 3.81, (1.84666, 23.9)),
        (449.023, d18, None),
        (0.0, 1.8, None),  # 19: stop
        (-1521.79, 3.79, (1.72342, 38)),  # 20
        (-56.635, 0.2, None),
        (62.045, 4.71, (1.51112, 60.5)),
        (-62.896, 0.2, None),
        (51.363, 7.33, (1.48749, 70.2)),
        (-37.536, 0.6, None),  # 25
        (-34.877, 1.66, (1.834, 37.2)),
        (171.367, 31.0, None),
        (53.779, 6.08, (1.50137, 56.4)),
        (-60.639, 0.2, None),
        (-294.279, 1.4, (1.834, 37.2)),  # 30
        (23.59, 7.58, (1.50137, 56.4)),
        (-115.543, 0.2, None),
        (53.827, 7.13, (1.51633, 64.2)),
        (-32.845, 1.5, None),
        (-31.53, 2.1, (1.63555, 22.7)),  # 35
        (-27.54, 1.4, (1.804, 46.6)),
        (208.408, 0.3, None),
        (48.872, 5.58, (1.50137, 56.4)),
        (-46.227, 5.0, None),
        (0.0, 30.0, (1.60342, 38)),  # 40
        (0.0, 16.2, (1.51633, 64.2)),
        (0.0, 10.8, None),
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
    # From surface 39, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[38:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
