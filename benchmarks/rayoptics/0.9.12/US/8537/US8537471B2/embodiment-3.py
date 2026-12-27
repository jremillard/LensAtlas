"""US8537471B2/embodiment-3: zoom lens, 18 elements, 102.99 to 290.935 mm, f/4.21 to 5.77.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d5, d9, d13, d19, d27, d32, d34
    1: (102.9898, 4.21434, 5.8727, 8.0933, 5.9925, 15.2912, 11.8476, 8.6848, 6.0878, 14.202907),
    2: (173.1271, 5.20002, None, 32.7338, 1.931, 13.4249, 8.8075, 1.6182, 22.0582, 14.228459),
    3: (290.9352, 5.77048, None, 53.334, 6.5429, 1.5006, 1.4568, 1.5967, 36.7596, 14.211288),
}


def rows(d5, d9, d13, d19, d27, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (98.2686, 5.3897, (1.48749, 70.4)),  # 1
        (-804.9274, 0.2959, None),
        (60.5231, 1.3, (1.88202, 37.2)),
        (42.3303, 7.945, (1.497, 81.6)),
        (253.6842, d5, None),  # 5
        (-119.8765, 0.8, (1.72825, 28.3)),
        (33.1677, 1.2645, None),
        (36.922, 4.1462, (1.94595, 18)),
        (329.3303, d9, None),
        (-801.4351, 0.8002, (1.67791, 55.5)),  # 10
        (29.3179, 9.1603, None),
        (35.1039, 4.9974, (1.68248, 48.2)),
        (-230.6744, d13, None),
        (37.3359, 0.8585, (1.94595, 18)),
        (19.9739, 2.539, None),  # 15
        (156.3487, 2.2561, (1.5924, 68.4)),
        (-256.9539, 0.3562, None),
        (22.7414, 5.485, (1.5425, 62.9)),
        (-51.259, d19, None),
        (0.0, 1.4866, None),  # 20: stop
        (186.3616, 0.8, (1.91082, 35.2)),
        (23.6378, 2.2367, None),
        (-49.8282, 1.0586, (1.94595, 18)),
        (-24.9804, 0.8, (1.8503, 32.2)),
        (-131.714, 2.672, None),  # 25
        (36.5661, 2.8378, (1.7567, 36.3)),
        (-133.308, d27, None),
        (-167.4807, 0.8001, (1.91082, 35.2)),
        (23.5332, 2.5622, (1.64831, 33.8)),
        (-22.337, 3.7787, None),  # 30
        (-18.7439, 0.8005, (1.91082, 35.2)),
        (246.086, d32, None),
        (-1055.7317, 5.2648, (1.94595, 18)),
        (-50.115, d34, None),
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
