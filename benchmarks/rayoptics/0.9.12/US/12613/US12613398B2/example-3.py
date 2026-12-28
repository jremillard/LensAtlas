"""US12613398B2/example-3: zoom lens, 28 elements, 28 to 504 mm, f/2.8 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d17, d26, d29
    1: (28.0, 2.8, 11.11, 0.74, 57.43, 15.85),
    2: (119.0, 2.8, 2.65, 44.08, 9.56, 20.37),
    3: (504.0, 5.0, 0.63, 62.1, 10.07, 1.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    32: (0.0, 1.77322e-06, -3.26624e-10, -3.11948e-12, 2.57352e-15),
}  # fmt: skip


def rows(d17, d26, d29):
    """Surfaces 1 to 51: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (312.415, 8.7, (1.48749, 70.2)),  # 1
        (-526.366, 0.2, None),
        (118.507, 18.93, (1.43875, 94.7)),
        (-201.493, 2.5, (1.6516, 58.5)),
        (-602.827, 0.3, None),  # 5
        (73.388, 15.98, (1.43875, 94.7)),
        (-10876.935, 2.5, (1.48749, 70.2)),
        (53.25, 18.29, None),
        (-212.675, 2.5, (1.755, 52.3)),
        (175.75, 9.73, None),  # 10
        (109.348, 9.83, (1.43387, 95.1)),
        (-195.197, 0.2, None),
        (66.803, 8.71, (1.43387, 95.1)),
        (584.388, 2.08, None),
        (299.691, 3.03, (1.75106, 43.1)),  # 15
        (0.0, 2.0, (1.83481, 42.7)),
        (209.231, d17, None),
        (69.557, 0.9, (1.75106, 43.1)),
        (17.145, 4.6, None),
        (-52.263, 4.75, (1.673, 38.3)),  # 20
        (-13.631, 0.8, (1.618, 63.3)),
        (42.549, 0.46, None),
        (25.692, 3.72, (1.6134, 44.3)),
        (-57.095, 0.96, None),
        (-26.891, 0.8, (1.53775, 74.7)),  # 25
        (170.641, d26, None),
        (-36.081, 0.8, (1.717, 47.9)),
        (37.154, 2.47, (1.84666, 23.8)),
        (211.066, d29, None),
        (0.0, 0.5, None),  # 30: stop
        (50.022, 6.35, (1.59522, 67.7)),
        (-62.652, 0.1, None),
        (135.459, 4.56, (1.43875, 94.7)),
        (-51.765, 0.1, None),
        (192.093, 5.74, (1.43875, 94.7)),  # 35
        (-28.092, 0.9, (1.8061, 40.9)),
        (442.761, 34.53, None),
        (18.4, 7.39, (1.43875, 94.7)),
        (-126.75, 3.4, None),
        (-200.583, 0.8, (1.6516, 58.5)),  # 40
        (11.739, 6.83, (1.60342, 38)),
        (-39.211, 1.39, None),
        (-24.344, 0.8, (1.95375, 32.3)),
        (17.897, 3.98, (1.56732, 42.8)),
        (-57.962, 0.1, None),  # 45
        (49.408, 1.03, (1.54072, 47.2)),
        (52.098, 2.19, (1.8592, 33)),
        (-404.43, 5.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),  # 50
        (0.0, 7.39, None),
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
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
