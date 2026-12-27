"""US8451542B2/embodiment-3: zoom lens, 17 elements, 103.09 to 291.629 mm, f/4.16 to 5.78.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d19, d24, d30
    1: (103.0904, 4.16474, 5.9036, 32.69, 6.5587, 14.7843, 4.6471, 15.547465),
    2: (173.3112, 5.20642, None, 64.4341, 5.4483, 7.3192, 1.0105, 19.279857),
    3: (291.6294, 5.78377, None, 78.0946, 2.3482, 1.0306, 1.1575, 39.746476),
}


def rows(d5, d8, d19, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (97.5817, 5.0, (1.48749, 70.4)),  # 1
        (0.0, 0.2, None),
        (77.3656, 1.2957, (1.64769, 33.8)),
        (44.9892, 7.0, (1.497, 81.6)),
        (207.3232, d5, None),  # 5
        (37.0111, 0.9534, (1.60342, 38)),
        (21.0897, 4.1187, (1.5168, 64.2)),
        (434.3839, d8, None),
        (-62.2615, 0.8, (1.72342, 38)),
        (20.5247, 0.3329, None),  # 10
        (29.9621, 2.3521, (1.94595, 18)),
        (-61.2509, 0.8324, (1.90366, 31.3)),
        (27.2215, 5.5904, None),
        (0.0, 13.0718, None),  # 14: stop
        (45.9242, 3.6831, (1.497, 81.6)),  # 15
        (-30.1777, 0.2369, None),
        (25.5567, 0.874, (1.68893, 31.2)),
        (13.2415, 4.8743, (1.497, 81.6)),
        (-131.0156, d19, None),
        (69.3636, 1.0105, (1.85135, 40.1)),  # 20
        (17.6279, 1.1714, None),
        (-67.0039, 3.1816, (1.72825, 28.3)),
        (-9.6923, 0.8, (1.72916, 54.7)),
        (56.8767, d24, None),
        (23.2284, 5.4641, (1.5168, 64.2)),  # 25
        (-18.28, 2.8156, None),
        (-15.7601, 0.8, (1.91082, 35.2)),
        (-58.9556, 0.2, None),
        (69.0992, 1.7409, (1.72342, 38)),
        (0.0, d30, None),  # 30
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
