"""US9097880B2/example-2: zoom lens, 8 elements, 18.2 to 52.1 mm, f/3.61 to 7. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d5, d13, d15, d17, d21
    1: (18.2, 3.61, 36.77, 21.61, -0.16, 9.92, 2.0, 7.91, 0.493464),
    2: (35.24, 5.29, 21.1, 7.08, -0.69, 10.96, 2.0, 17.27, 0.497598),
    3: (52.1, 7.0, 14.63, 2.66, -1.21, 11.07, 1.95, 27.62, 0.485321),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.489598, 2.05544e-05, 8.29112e-08, 1.9655e-10, 1.815e-14),
    6: (-0.681908, 1.00935e-04, 1.41205e-06, -6.67307e-09, 5.14516e-10),
    13: (0.0, 2.4889e-04, 1.5284e-06, 8.21576e-08, 0.0),
    17: (0.0, -1.29737e-05, -9.39646e-09, -7.15201e-10, 8.18626e-12),
}  # fmt: skip


def rows(d4, d5, d13, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (335.246, 2.0, (1.85135, 40.1)),  # 1
        (13.76, 3.21, None),
        (17.153, 2.7, (1.92286, 20.9)),
        (28.292, d4, None),
        (0.0, d5, None),  # 5: stop
        (10.457, 3.5, (1.58313, 59.4)),
        (40.325, 0.36, None),
        (19.255, 1.8, (1.60311, 60.6)),
        (228.119, 0.93, None),
        (-19.704, 1.1, (1.84666, 23.8)),  # 10
        (201.902, 0.89, None),
        (127.08, 1.7, (1.55332, 71.7)),
        (-24.283, d13, None),
        (-235.335, 1.8, (1.80518, 25.4)),
        (-32.191, d15, None),  # 15
        (-13.421, 1.2, (1.76802, 49.2)),
        (-54.777, d17, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 20
        (0.0, d21, None),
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
