"""US9915811B2/table-16: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 45.3, 25.017, 4.76, 25.512, 67.858842),
    2: (35.0, 4.6, 39.0, 15.078, 9.11, 16.772, 76.599503),
    3: (43.87, 4.6, 32.4, 7.178, 15.727, 6.242, 87.129257),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 3.705e-06, -3.363e-10, 2.667e-12, -5.605e-15),
    29: (0.0, -3.038e-06, 1.496e-09, -4.796e-12, 4.379e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (67.231, 3.0, (1.816, 46.6)),  # 1
        (25.667, 0.2, (1.52972, 42.7)),
        (21.526, 9.05, None),
        (61.714, 1.65, (1.72916, 54.7)),
        (35.265, 9.01, None),  # 5
        (-73.925, 1.65, (1.618, 63.4)),
        (45.555, 5.35, None),
        (55.892, 9.67, (1.6134, 44.3)),
        (-107.223, d9, None),
        (67.588, 3.29, (1.5927, 35.3)),  # 10
        (210.129, 2.18, None),
        (133.613, 1.5, (1.8, 29.9)),
        (30.653, 6.61, (1.59551, 39.2)),
        (-170.797, 6.487, None),
        (60.717, 4.2, (1.43875, 95)),  # 15
        (-113.763, 1.45, None),
        (0.0, d17, None),  # 17: stop
        (-153.492, 1.5, (1.816, 46.6)),
        (30.409, 4.84, (1.65412, 39.7)),
        (-85.686, 0.83, None),  # 20
        (-146.449, 1.5, (1.834, 37.2)),
        (88.637, 0.84, None),
        (72.008, 2.18, (1.80518, 25.4)),
        (218.003, d24, None),
        (33.784, 6.3, (1.762, 40.1)),  # 25
        (0.0, 1.5, (1.83481, 42.7)),
        (22.07, 11.68, (1.497, 81.6)),
        (-54.28, 0.75, None),
        (-4942.873, 0.3, (1.52972, 42.7)),
        (-4942.873, 1.5, (1.834, 37.2)),  # 30
        (37.317, 7.17, (1.48749, 70.2)),
        (-102.018, d32, None),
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
