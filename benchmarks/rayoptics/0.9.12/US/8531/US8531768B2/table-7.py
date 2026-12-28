"""US8531768B2/table-7: zoom lens, 10 elements, 16.22 to 53.51 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d22
    1: (16.22, 3.6, 47.1, 25.52, 6.112, 7.483, 3.181335),
    2: (28.69, 5.0, 26.4, 11.262, 20.345, 5.977, 3.180841),
    3: (53.51, 5.8, 14.8, 2.949, 45.748, 2.0, 3.175533),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.077e-05, 2.678e-07, -6.677e-10),
    4: (0.0, -1.013e-04, 3.274e-07, -1.139e-09),
    8: (-1.495, 1.843e-05, 1.034e-07, 0.0),
    9: (0.0, 5.859e-05, -4.389e-08, 0.0),
    17: (0.0, 1.899e-05, -9.932e-08, 2.394e-10),
    18: (0.0, 3.258e-05, -1.799e-07, 4.226e-10),
    20: (0.0, 8.034e-07, 1.338e-07, -4.239e-10),
}  # fmt: skip


def rows(d6, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (500.0, 1.2, (1.8042, 46.5)),  # 1
        (15.72, 4.371, None),
        (32.168, 1.4, (1.54358, 55.7)),
        (24.4, 0.1, None),
        (24.846, 2.908, (1.84666, 23.8)),  # 5
        (62.17, d6, None),
        (0.0, 0.2, None),  # 7: stop
        (14.679, 3.4, (1.6935, 53.2)),
        (-39.498, 0.1, None),
        (23.683, 3.4, (1.618, 63.4)),  # 10
        (-30.733, 0.8, (1.68893, 31.2)),
        (11.07, 1.604, None),
        (-131.215, 1.618, (1.72916, 54.7)),
        (-17.776, 1.065, None),
        (-87.264, 0.8, (1.6968, 55.5)),  # 15
        (19.468, d16, None),
        (178.487, 5.357, (1.54358, 55.7)),
        (-30.729, d18, None),
        (-42.495, 1.6, (1.54358, 55.7)),
        (-53.879, 0.2, None),  # 20
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, d22, None),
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
