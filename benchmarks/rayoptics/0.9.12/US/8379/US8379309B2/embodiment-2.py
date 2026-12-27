"""US8379309B2/embodiment-2: zoom lens, 17 elements, 103 to 290.988 mm, f/4.2 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d14, d19, d24, d30
    1: (103.0004, 4.19521, 5.9176, 31.8494, 6.7064, 13.0704, 14.779, 4.8873, 15.540106),
    2: (173.137, 5.20078, None, 64.2689, 5.4465, 12.8671, 7.3453, 0.9823, 19.314975),
    3: (290.9875, 5.77104, None, 78.0862, 2.343, 12.2986, 1.0405, 0.9769, 39.545717),
}


def rows(d5, d8, d14, d19, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (97.4862, 5.0, (1.497, 81.6)),  # 1
        (0.0, 0.2, None),
        (77.3293, 1.3148, (1.66446, 35.9)),
        (45.145, 7.0, (1.497, 81.6)),
        (207.5201, d5, None),  # 5
        (36.712, 0.964, (1.60342, 38)),
        (21.0702, 4.1148, (1.5168, 64.2)),
        (349.9036, d8, None),
        (-64.6153, 0.8, (1.72342, 38)),
        (20.3886, 0.3021, None),  # 10
        (28.4769, 2.3531, (1.94595, 18)),
        (-71.054, 0.9241, (1.90366, 31.3)),
        (26.1168, 5.6018, None),
        (0.0, d14, None),  # 14: stop
        (46.6674, 3.6687, (1.497, 81.6)),  # 15
        (-29.8586, 0.2448, None),
        (25.8134, 0.8737, (1.68893, 31.2)),
        (13.2775, 4.8623, (1.497, 81.6)),
        (-126.1962, d19, None),
        (68.0915, 1.0331, (1.85135, 40.1)),  # 20
        (17.5955, 1.1737, None),
        (-68.8514, 3.1757, (1.72825, 28.3)),
        (-9.7544, 0.8, (1.72916, 54.7)),
        (54.3116, d24, None),
        (22.9474, 5.5415, (1.5168, 64.2)),  # 25
        (-18.3046, 2.8424, None),
        (-15.8126, 0.8, (1.91082, 35.2)),
        (-59.0815, 0.2, None),
        (67.131, 1.7241, (1.72342, 38)),
        (1427.7344, d30, None),  # 30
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
