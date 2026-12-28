"""US10295806B2/embodiment-17: zoom lens, 21 elements, 20 to 90 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d15, d19, d23, d24, d32
    1: (20.0, 4.0, 37.87, 1.11, 6.08, 39.64, 13.43, 2.8),
    2: (38.0, 4.0, 22.25, 20.71, 3.01, 23.11, 7.66, 8.56),
    3: (90.0, 4.0, 9.8, 42.01, 2.83, 2.0, 1.78, 14.44),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.26498, 3.69843e-07, 9.50114e-10, -2.62388e-12, 5.15834e-15, -5.81454e-18, 3.39437e-21, -7.97543e-25),
    25: (-55.3776, -7.80282e-06, -1.04302e-08, -1.47914e-11, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d19, d23, d24, d32):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (176.89, 2.29, (1.7725, 49.6)),  # 1
        (34.297, 15.7, None),
        (-154.893, 1.7, (1.755, 52.3)),
        (145.54, 1.94, None),
        (66.217, 5.19, (1.80809, 22.8)),  # 5
        (216.955, 2.54, None),
        (429.636, 4.59, (1.59522, 67.7)),
        (-134.83, 8.19, None),
        (75.696, 1.4, (1.85478, 24.8)),
        (40.148, 7.1, (1.43875, 94.9)),  # 10
        (927.117, 0.2, None),
        (121.317, 3.72, (1.497, 81.5)),
        (-260.102, 0.2, None),
        (105.642, 4.35, (1.618, 63.3)),
        (-135.913, d15, None),  # 15
        (80.065, 1.0, (2.001, 29.1)),
        (28.542, 4.5, None),
        (-58.03, 1.0, (1.7725, 49.6)),
        (177.126, d19, None),
        (48.868, 3.36, (1.84666, 23.8)),  # 20
        (-96.96, 1.3, None),
        (-36.621, 1.0, (1.53775, 74.7)),
        (87.183, d23, None),
        (0.0, d24, None),  # 24: stop
        (124.261, 4.68, (1.59522, 67.7)),  # 25
        (-61.364, 7.89, None),
        (111.142, 1.2, (1.95375, 32.3)),
        (41.377, 1.0, None),
        (41.279, 3.9, (1.497, 81.5)),
        (-363.703, 0.2, None),  # 30
        (482.971, 4.91, (1.497, 81.5)),
        (-28.838, d32, None),
        (-26.251, 2.0, (1.91082, 35.3)),
        (-27.018, 8.96, None),
        (185.086, 2.73, (1.95906, 17.5)),  # 35
        (-56.14, 1.2, (1.7847, 26.3)),
        (27.385, 19.0, None),
        (35.65, 7.48, (1.43875, 94.9)),
        (-38.143, 1.2, (1.95375, 32.3)),
        (-105.322, 34.35, None),  # 40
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
