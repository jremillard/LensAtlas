"""US12399352B2/example-6: zoom lens, 14 elements, 20.6 to 58.91 mm, f/4.12 to 6.31. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d11, d20, d22, d24, d26
    1: (20.6, 4.12, 45.9, 0.69, 33.23, 3.91, 4.71, 6.84, 27.1),
    2: (35.03, 5.2, None, 10.05, 14.33, 2.99, 5.64, 22.21, 27.92),
    3: (58.91, 6.31, None, 23.93, 1.58, 0.58, 8.05, 28.13, 45.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 2.34212e-05, 2.65808e-07, -1.22942e-10, -1.2794e-11),
    24: (0.0, 2.47727e-05, 1.23081e-07, 1.2419e-09, -1.64146e-11),
}  # fmt: skip


def rows(d3, d11, d20, d22, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.873, 1.5, (1.76182, 26.5)),  # 1
        (51.326, 5.35, (1.71999, 50.2)),
        (161.429, d3, None),
        (129.661, 1.5, (1.8707, 40.7)),
        (18.545, 6.19, None),  # 5
        (91.584, 1.3, (1.755, 52.3)),
        (24.609, 6.73, None),
        (-36.819, 1.2, (1.497, 81.5)),
        (82.954, 0.25, None),
        (43.868, 5.83, (1.8919, 37.1)),  # 10
        (-66.028, d11, None),
        (-562.956, 3.0, (1.59282, 68.6)),
        (-53.369, 4.84, None),
        (0.0, 0.8, None),  # 14: stop
        (32.842, 3.45, (1.55032, 75.5)),  # 15
        (-18.593, 1.0, (1.755, 52.3)),
        (-114.029, 4.2, None),
        (36.476, 1.0, (1.8707, 40.7)),
        (15.972, 5.33, (1.5941, 60.5)),
        (-43.901, d20, None),  # 20
        (45.177, 1.2, (1.8707, 40.7)),
        (19.683, d22, None),
        (-50.553, 2.5, (1.5311, 55.9)),
        (-38.515, d24, None),
        (-52.948, 4.01, (1.51742, 52.2)),  # 25
        (-32.289, d26, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
