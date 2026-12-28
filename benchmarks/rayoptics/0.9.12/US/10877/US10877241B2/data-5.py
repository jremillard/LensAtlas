"""US10877241B2/data-5: zoom lens, 19 elements, 72.1 to 195 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d14, d17, d26, d29, d34
    1: (72.1, 2.89, 16.7, 6.17, 7.46, 6.45, 7.57, 11.52, 15.07, 9.5),
    2: (118.62, 2.89, 10.34, 39.95, 5.69, 9.59, 4.43, 7.3, 15.39, 15.17),
    3: (195.0, 2.89, 6.33, 62.44, 2.18, 12.63, 1.39, 1.0, 19.86, 20.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (0.0, -4.96331e-06, -6.79898e-09, 6.89175e-13, -1.69107e-14),
    26: (0.0, 6.32053e-06, -5.35102e-09, 9.97561e-12, -5.18592e-15),
    33: (-0.695822, 2.6484e-06, -3.73518e-09, 2.1953e-11, -9.36425e-14),
    34: (0.0, -7.49418e-06, 2.68983e-09, -6.11648e-12, -2.13251e-14),
}  # fmt: skip


def rows(d6, d11, d14, d17, d26, d29, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (102.81, 8.12, (1.497, 81.5)),  # 1
        (962.108, 0.2, None),
        (99.499, 2.7, (1.6134, 44.3)),
        (51.536, 0.1, None),
        (51.757, 12.23, (1.43875, 94.7)),  # 5
        (877.113, d6, None),
        (-405.163, 1.4, (1.59522, 67.7)),
        (52.382, 4.68, None),
        (-69.233, 1.4, (1.56732, 42.8)),
        (57.11, 3.79, (1.85478, 24.8)),  # 10
        (612.471, d11, None),
        (0.0, 1.0, None),  # 12: stop
        (68.751, 6.95, (1.43875, 94.7)),
        (-54.332, d14, None),
        (-39.079, 1.5, (1.816, 46.6)),  # 15
        (59.546, 4.12, (2.00069, 25.5)),
        (-202.953, d17, None),
        (119.989, 1.4, (1.84666, 23.8)),
        (62.71, 0.15, None),
        (36.102, 9.03, (1.48749, 70.2)),  # 20
        (-41.91, 1.4, (1.6668, 33)),
        (64.8, 0.15, None),
        (36.722, 9.32, (1.48749, 70.2)),
        (-66.62, 0.15, None),
        (38.106, 6.8, (1.58313, 59.4)),  # 25
        (-110.952, d26, None),
        (101.192, 2.37, (1.80518, 25.4)),
        (474.008, 1.2, (1.804, 46.5)),
        (24.082, d29, None),
        (-307.903, 1.6, (1.76385, 48.5)),  # 30
        (36.156, 10.16, (1.72047, 34.7)),
        (-50.316, 4.56, None),
        (-20.989, 2.0, (1.58913, 61.1)),
        (-56.517, d34, None),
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
