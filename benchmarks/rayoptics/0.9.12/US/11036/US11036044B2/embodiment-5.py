"""US11036044B2/embodiment-5: lens with several focus positions, 17 elements, 24.54 to 24.62 mm,
f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d26, d29, d31
    1: (24.54, 1.45, 41.4, 8.92, 4.44, 13.33),
    2: (24.46, 1.44, 41.5, 5.82, 7.54, 13.32),
    3: (24.62, 1.45, 41.31, 11.74, 1.62, 13.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -5.5766e-06, -9.40593e-09, 5.84881e-12, -3.17028e-14),
    23: (0.0, -1.09975e-05, -1.48146e-09, -9.36205e-12, -5.31145e-15),
}  # fmt: skip


def rows(d26, d29, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.88, 2.99, (1.83481, 42.7)),  # 1
        (27.026, 8.34, None),
        (71.747, 3.0, (1.58313, 59.4)),
        (25.706, 6.93, None),
        (92.706, 4.95, (1.883, 40.8)),  # 5
        (-127.713, 0.7, None),
        (-97.467, 2.5, (1.497, 81.5)),
        (39.023, 5.83, (1.83481, 42.7)),
        (-1070.546, 3.79, None),
        (46.333, 5.98, (1.83481, 42.7)),  # 10
        (-47.248, 1.9, (1.54814, 45.8)),
        (21.482, 5.07, None),
        (-53.687, 1.4, (1.65412, 39.7)),
        (197.561, 0.15, None),
        (29.239, 6.73, (1.43387, 95.1)),  # 15
        (-44.333, 2.59, None),
        (0.0, 7.21, None),  # 17: stop
        (-17.904, 3.78, (1.60311, 60.6)),
        (-15.383, 2.15, (1.80518, 25.4)),
        (-48.206, 0.25, None),  # 20
        (97.922, 8.54, (1.618, 63.3)),
        (-29.308, 0.25, None),
        (-162.434, 5.28, (1.804, 46.6)),
        (-36.488, 2.77, None),
        (90.313, 2.54, (1.84666, 23.8)),  # 25
        (114.916, d26, None),
        (-2328.457, 1.5, (1.7725, 49.6)),
        (74.461, 7.03, (1.48749, 70.2)),
        (-94.128, d29, None),
        (-111.186, 1.5, (1.883, 40.8)),  # 30
        (-438.335, d31, None),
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
