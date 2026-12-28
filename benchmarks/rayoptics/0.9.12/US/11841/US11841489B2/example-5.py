"""US11841489B2/example-5: zoom lens, 24 elements, 33.05 to 581.87 mm, f/4.1 to 7.2. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d35, d38, d40, d42
    1: (33.05, 4.1, 31.69, 0.8, 56.37, 1.2, 30.79, 1.5, 14.32),
    2: (140.67, 5.9, 8.74, 69.66, 17.64, 7.7, 19.31, 9.01, 39.28),
    3: (581.87, 7.2, 2.13, 117.45, 1.52, 1.36, 24.32, 28.8, 46.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    34: (0.0, -2.0274e-05, -8.62308e-09, 0.0, 0.0),
    35: (0.0, -1.55557e-06, -4.58763e-09, -7.70161e-12, 0.0),
    39: (0.0, 8.69486e-06, -6.30755e-09, 0.0, 0.0),
    40: (0.0, 3.44567e-06, -1.80194e-08, 2.9562e-11, -7.04293e-14),
}  # fmt: skip


def rows(d7, d15, d35, d38, d40, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (223.853, 1.6, (1.883, 40.8)),  # 1
        (113.461, 8.76, (1.43875, 94.7)),
        (-7333.776, 0.15, None),
        (115.066, 7.2, (1.43875, 94.7)),
        (647.35, 0.15, None),  # 5
        (159.127, 4.98, (1.497, 81.5)),
        (765.639, d7, None),
        (91.064, 1.8, (1.80311, 46.7)),
        (26.688, 9.72, None),
        (-83.582, 1.4, (1.72788, 54.9)),  # 10
        (76.171, 0.15, None),
        (45.585, 5.11, (1.84666, 23.8)),
        (-571.011, 8.84, None),
        (-36.426, 1.4, (1.59282, 68.6)),
        (-209.675, d15, None),  # 15
        (0.0, 0.5, None),  # 16: stop
        (33.903, 5.16, (1.65412, 39.7)),
        (-96.183, 1.5, (1.53775, 74.7)),
        (108.454, 3.24, None),
        (41.851, 3.65, (1.48749, 70.2)),  # 20
        (-137.968, 1.3, (1.95375, 32.3)),
        (80.578, 2.63, None),
        (282.536, 1.2, (2.0509, 26.9)),
        (27.481, 5.52, (1.48749, 70.2)),
        (-59.637, 0.15, None),  # 25
        (34.183, 5.19, (1.6727, 32.1)),
        (-55.307, 2.44, None),
        (-36.723, 5.58, (1.85478, 24.8)),
        (-23.88, 1.2, (1.804, 46.6)),
        (140.439, 1.82, None),  # 30
        (32.792, 6.67, (1.497, 81.5)),
        (-36.536, 1.2, (2.0509, 26.9)),
        (-107.126, 0.15, None),
        (1059.034, 5.43, (1.58313, 59.4)),
        (-27.868, d35, None),  # 35
        (65.301, 2.63, (1.85478, 24.8)),
        (-432.146, 1.0, (1.804, 46.5)),
        (21.709, d38, None),
        (-28.832, 1.2, (1.497, 81.5)),
        (245.015, d40, None),  # 40
        (74.912, 3.12, (1.72047, 40)),
        (586.438, d42, None),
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
