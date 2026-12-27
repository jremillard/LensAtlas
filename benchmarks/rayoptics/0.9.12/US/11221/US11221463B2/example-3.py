"""US11221463B2/example-3: zoom lens, 14 elements, 8.16 to 24.51 mm, f/4.08. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d9, d11, d21
    1: (8.16, 4.08, 57.81, 25.82, 25.29, 1.0),
    2: (14.14, 4.08, None, 9.46, 14.84, 15.23),
    3: (24.51, 4.08, None, 2.74, 5.89, 38.22),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -4.2818e-06, -1.90319e-09, 0.0),
    4: (-0.913, -8.67631e-06, -9.78077e-09, 0.0),
    10: (0.0, -1.5019e-05, -2.02268e-08, 0.0),
    11: (0.0, -4.83256e-06, 1.48086e-08, 0.0),
    13: (0.0, -9.32952e-06, 2.52688e-08, -1.96681e-10),
    14: (0.0, 1.94094e-05, -1.35639e-08, -5.15177e-10),
    22: (0.0, 9.53741e-07, -8.54316e-09, 0.0),
    23: (0.0, -2.3545e-06, -5.04363e-08, 0.0),
}  # fmt: skip


def rows(d9, d11, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.184, 2.0, (1.816, 46.62)),  # 1
        (24.522, 2.21, None),
        (26.943, 2.06, (1.6968, 55.46)),
        (14.294, 10.84, None),
        (98.157, 2.06, (1.437, 95.1)),  # 5
        (26.568, 8.58, None),
        (-28.232, 0.96, (1.437, 95.1)),
        (524.943, 3.97, (2.0033, 28.27)),
        (-72.271, d9, None),
        (19.531, 2.13, (1.55332, 71.68)),  # 10
        (26.837, d11, None),
        (0.0, 1.3, None),  # 12: stop
        (15.329, 6.61, (1.497, 81.54)),
        (-97.721, 3.98, None),
        (18.982, 1.91, (1.437, 95.1)),  # 15
        (256.693, 1.0, (1.816, 46.62)),
        (17.092, 0.96, None),
        (39.264, 4.05, (1.497, 81.61)),
        (-9.544, 0.9, (1.816, 46.62)),
        (22.887, 3.0, (1.54072, 47.23)),  # 20
        (-14.758, d21, None),
        (34.698, 4.8, (1.4971, 81.56)),
        (-224.249, 1.87, None),
        (-28.924, 1.5, (2.001, 29.13)),
        (-36.179, 15.6, None),  # 25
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
