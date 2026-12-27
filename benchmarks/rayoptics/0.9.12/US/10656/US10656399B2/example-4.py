"""US10656399B2/example-4: zoom lens, 21 elements, 4.85 to 173.44 mm, f/1.63 to 4. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d10, d18, d26, d31
    1: (4.85, 1.63, 33.825, 0.6, 50.04, 19.82, 5.81),
    2: (28.43, 2.87, None, 34.01, 16.63, 8.86, 16.78),
    3: (173.44, 4.0, None, 49.49, 1.15, 22.11, 3.52),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 3.73016e-05, -2.44611e-07, 1.05667e-09),
    20: (0.0, -5.41756e-06, -2.01787e-09, 0.0),
    21: (0.0, 3.81261e-05, 3.24222e-08, 0.0),
}  # fmt: skip


def rows(d10, d18, d26, d31):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (303.491, 1.46, (1.7725, 49.6)),  # 1
        (68.178, 11.95, (1.43875, 94.93)),
        (-120.201, 0.2, None),
        (-412.807, 1.0, (1.734, 51.47)),
        (64.262, 8.54, (1.43875, 94.93)),  # 5
        (-183.839, 0.1, None),
        (60.295, 7.61, (1.43875, 94.93)),
        (-221.602, 0.1, None),
        (46.329, 6.34, (1.72916, 54.68)),
        (87.257, d10, None),  # 10
        (130.5, 1.1, (1.80139, 45.45)),
        (9.885, 4.59, None),
        (-12.135, 0.52, (1.72916, 54.68)),
        (-197.219, 0.2, None),
        (53.722, 2.4, (1.92119, 23.96)),  # 15
        (-25.559, 0.82, None),
        (-15.814, 0.5, (1.43875, 94.93)),
        (1866.84, d18, None),
        (0.0, 1.1, None),  # 19: stop
        (27.319, 5.0, (1.497, 81.54)),  # 20
        (-79.395, 1.41, None),
        (60.427, 0.7, (1.7725, 49.6)),
        (41.717, 4.3, (1.43875, 94.93)),
        (-23.433, 0.2, None),
        (-208.826, 0.6, (1.72916, 54.68)),  # 25
        (31.122, d26, None),
        (30.089, 3.5, (1.43875, 94.93)),
        (-28.858, 0.1, None),
        (21.149, 3.15, (1.43875, 94.93)),
        (-37.098, 0.6, (1.8044, 39.59)),  # 30
        (120.0, d31, None),
        (31.728, 0.7, (1.816, 46.62)),
        (7.957, 3.39, (1.53172, 48.84)),
        (-114.251, 0.8, None),
        (13.892, 0.8, (1.72916, 54.68)),  # 35
        (7.0, 2.5, (1.43875, 94.93)),
        (76.08, 4.45, None),
        (0.0, 2.12, (1.51633, 64.14)),
        (0.0, 0.4, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
