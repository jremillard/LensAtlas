"""US8004772B2/table-2: zoom lens, 8 elements, 4.207 to 21.123 mm, f/2.91 to 6.12. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (4.2071, 2.90782, 46.1595, 14.376, 1.7728, 3.8761, 0.421411),
    2: (10.2045, 5.0238, None, 4.3, 9.7004, 2.8581, 0.379865),
    3: (21.1228, 6.11771, None, 0.2, 21.4167, 2.6724, 0.407516),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.0066e-06, 1.42786e-06, -2.21841e-08, 4.62309e-11, 0.0, 0.0),
    2: (-1.50376, 9.16971e-04, 9.94477e-06, -3.6957e-06, 2.88772e-07, -9.37503e-09, 1.08167e-10),
    3: (0.0, 1.33735e-04, 8.26828e-06, -2.36263e-06, 1.72041e-07, -5.39358e-09, 6.14991e-11),
    5: (0.0, -7.21745e-04, -2.78703e-06, -1.01123e-05, 2.41573e-06, -3.1827e-07, 1.76444e-08),
    14: (0.0, 3.84582e-04, -4.88167e-05, 2.35198e-06, 4.74331e-08, -3.53285e-09, 0.0),
    15: (0.0, 5.69667e-04, -3.94e-05, 1.79407e-06, 3.36301e-08, -2.29056e-09, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (188.923, 1.06, (1.85976, 40.6)),  # 1
        (5.445, 1.732, None),
        (9.226, 1.98, (1.99537, 20.7)),
        (17.36, d4, None),
        (4.949, 1.559, (1.80434, 40.8)),  # 5
        (117.925, 0.153, None),
        (13.152, 1.05, (1.72916, 54.7)),
        (-21.475, 0.01, (1.56732, 42.8)),
        (-21.475, 0.4, (1.76182, 26.6)),
        (3.748, 0.583, None),  # 10
        (22.339, 1.015, (1.6968, 55.5)),
        (-19.41, 0.4, None),
        (0.0, d13, None),  # 13: stop
        (-116.084, 1.407, (1.68863, 52.8)),
        (-12.096, d15, None),  # 15
        (0.0, 0.28, (1.5168, 64.2)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d19, None),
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
