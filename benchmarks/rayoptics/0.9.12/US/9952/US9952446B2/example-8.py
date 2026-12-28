"""US9952446B2/example-8: zoom lens, 11 elements, 17.26 to 86.34 mm, f/1.85 to 2.47. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d12, d19, d21
    1: (17.26, 1.85, 9.86, 2.14, 15.45, 6.54, 7.0),
    2: (48.58, 2.03, 3.53, 12.28, 5.31, 4.18, 9.36),
    3: (86.34, 2.47, 1.99, 16.63, 0.96, 7.89, 5.65),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.572217, 5.33522e-05, 2.24784e-07, -1.30744e-08),
    14: (0.0, 1.34763e-04, -1.93585e-06, 0.0),
}  # fmt: skip


def rows(d7, d12, d19, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.785, 4.35, (1.48749, 70.2)),  # 1
        (-233.42, 0.15, None),
        (26.269, 6.28, (1.497, 81.5)),
        (166.295, 6.34, None),
        (27.129, 5.83, (1.48749, 70.2)),  # 5
        (-128.561, 1.2, (1.90366, 31.3)),
        (24.54, d7, None),
        (32.816, 0.7, (2.001, 29.1)),
        (9.886, 2.71, None),
        (-9.293, 0.7, (1.6968, 55.5)),  # 10
        (22.115, 1.43, (1.95906, 17.5)),
        (-53.299, d12, None),
        (9.359, 3.9, (1.6935, 53.2)),
        (-36.781, 1.18, None),
        (0.0, 2.2, None),  # 15: stop
        (-16.465, 0.6, (1.85478, 24.8)),
        (9.121, 0.34, None),
        (12.877, 2.67, (1.48749, 70.2)),
        (-14.437, d19, None),
        (16.996, 2.04, (1.91082, 35.3)),  # 20
        (-105.99, d21, None),
        (0.0, 2.34, (1.51633, 64.1)),
        (0.0, 4.0, None),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
