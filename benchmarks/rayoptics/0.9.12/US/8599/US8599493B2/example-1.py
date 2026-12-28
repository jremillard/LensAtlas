"""US8599493B2/example-1: zoom lens, 14 elements, 3.4 to 33.99 mm, f/1.65 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d11, d17, d22, d27, d29
    1: (3.4, 1.65, 41.41, 0.8, 30.52, 6.07, 4.68, 0.49481),
    2: (16.51, 2.68, 10.3, 22.09, 9.24, 3.05, 7.7, 0.484616),
    3: (33.99, 3.0, 5.04, 28.81, 2.51, 5.13, 5.62, 0.495926),
}

ASPHERES = {  # surface: K, A3, A4, ... A9
    19: (-0.645262, 6.34587e-05, 0.0, 7.85935e-06, 0.0, 1.74595e-07, 0.0, -2.57266e-10),
    20: (0.0, 1.10048e-04, 0.0, 2.44525e-05, 0.0, -1.79303e-07, 0.0, 1.49523e-09),
}  # fmt: skip


def rows(d11, d17, d22, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (107.068, 2.2, (2.00069, 25.5)),  # 1
        (35.07, 8.46, None),
        (-1192.69, 4.7, (1.48749, 70.2)),
        (-80.519, 3.97, None),
        (-35.196, 2.0, (1.69895, 30.1)),  # 5
        (-4022.775, 5.26, (1.804, 46.6)),
        (-49.538, 0.2, None),
        (82.474, 5.12, (1.60311, 60.6)),
        (-81.176, 0.2, None),
        (32.774, 4.14, (1.6968, 55.5)),  # 10
        (155.749, d11, None),
        (35.78, 0.7, (1.83481, 42.7)),
        (7.479, 4.52, None),
        (-30.808, 0.7, (1.804, 46.6)),
        (21.273, 0.66, None),  # 15
        (15.903, 1.97, (1.95906, 17.5)),
        (76.029, d17, None),
        (0.0, 0.7, None),  # 18: stop
        (9.4, 3.31, (1.6935, 53.2)),
        (1048.075, 2.17, None),  # 20
        (21.485, 0.7, (1.8061, 33.3)),
        (8.085, d22, None),
        (12.681, 2.13, (1.6968, 55.5)),
        (-34.677, 0.3, None),
        (30.396, 3.35, (1.60311, 60.6)),  # 25
        (-9.995, 0.7, (1.92286, 18.9)),
        (-464.076, d27, None),
        (0.0, 4.2, (1.51633, 64.1)),
        (0.0, d29, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
