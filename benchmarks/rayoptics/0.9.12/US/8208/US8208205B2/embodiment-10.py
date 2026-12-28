"""US8208205B2/embodiment-10: zoom lens, 5 elements, 6.68 to 18.94 mm, f/3.45 to 5.76. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (6.68, 3.45, 30.12, 13.5, 11.1, 0.979336),
    2: (12.81, 4.6, 16.83, 3.74, 15.94, 0.979919),
    3: (18.94, 5.76, 11.56, 0.3, 20.79, 0.961877),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.28936, -2.75567e-05, 1.10586e-05, -7.89985e-07, 1.97858e-08),
    5: (0.0, -1.21065e-03, -2.98919e-05, -2.4814e-05, 1.37032e-06),
    6: (0.0, -1.94032e-03, -1.16006e-04, 0.0, 0.0),
    10: (0.0, 2.05376e-03, 9.54232e-05, -2.57044e-08, -8.48801e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-19.556, 1.0, (1.864, 40.6)),  # 1
        (8.264, 1.76, None),
        (15.902, 1.5, (1.84666, 23.8)),
        (-180.043, d4, None),
        (5.605, 2.0, (1.55332, 71.7)),  # 5: stop
        (-8.013, 0.38, None),
        (-3.938, 0.8, (1.48749, 70.2)),
        (-4.36, 0.1, None),
        (23.118, 0.5, (1.80486, 24.7)),
        (7.603, d10, None),  # 10
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d12, None),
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
