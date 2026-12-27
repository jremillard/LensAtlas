"""US8184388B2/example-1: zoom lens, 10 elements, 6.501 to 31.03 mm, f/3.3 to 5.01. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d15, d17
    1: (6.5006, 3.3, 33.287, 0.41, 8.25545, 3.83726, 3.25434),
    2: (14.0234, 4.4958, None, 4.53037, 4.24283, 9.10952, 2.86803),
    3: (31.03, 5.0148, None, 10.42393, 0.71425, 11.2303, 3.01406),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-8.3595, 6.777e-06, 4.8987e-07, -1.1193e-08, 8.2773e-11),
    4: (-71.6612, -3.4631e-04, 4.1685e-05, -1.0511e-06, 9.8078e-09),
    5: (0.1289, 9.9969e-04, -1.0694e-04, 1.1147e-05, -2.1862e-07),
    10: (-4.1034, 2.5993e-03, -1.2324e-04, 2.5923e-05, -1.5674e-06),
    11: (5.0838, 1.6134e-03, -3.4491e-05, 2.3294e-05, -1.3404e-06),
    16: (-1639.3391, 1.1542e-03, -1.0583e-04, 6.0609e-06, -1.3707e-07),
}  # fmt: skip


def rows(d3, d8, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.2504, 0.8, (1.84666, 23.78)),  # 1
        (10.8388, 3.07, (1.58233, 59.3)),
        (-88.3149, d3, None),
        (-16.6948, 0.7, (1.52542, 55.78)),
        (6.988, 3.0592, None),  # 5
        (-5.8768, 0.41, (1.61772, 49.81)),
        (663.1573, 1.1112, (1.92286, 18.9)),
        (-16.703, d8, None),
        (0.0, -0.1, None),  # 9: stop
        (5.7757, 2.2435, (1.58233, 59.3)),  # 10
        (-13.3999, 0.2, None),
        (4.6926, 1.2413, (1.48749, 70.23)),
        (5.6412, 0.434, (1.63387, 23.38)),
        (9.5034, 0.4, (1.92286, 18.9)),
        (3.4881, d15, None),  # 15
        (47.4492, 1.9, (1.53113, 55.8)),
        (-12.1485, d17, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
        (0.0, 0.6, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
