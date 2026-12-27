"""US8081253B2/example-8: zoom lens, 7 elements, 5.08 to 20.32 mm, f/2.62 to 6.11. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d15
    1: (5.08, 2.62, 39.175, 13.39, 1.5, 2.0, 3.44),
    2: (8.03, 3.32, None, 7.44, 3.3, 4.08, 2.84),
    3: (20.32, 6.11, None, 0.8, 5.0, 15.54, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.6394e-04, -1.77404e-06, 1.1085e-08),
    2: (-1.104, 4.7131e-04, 4.05687e-06, 0.0),
    6: (-1.64, 1.5766e-03, -8.51162e-06, 0.0),
    7: (0.0, 2.75909e-04, -1.55051e-05, 1.07061e-06),
    9: (0.401, 4.74056e-04, 7.93782e-05, 0.0),
    11: (0.0, 3.16241e-04, 2.13256e-05, 0.0),
    15: (-1.481, 3.76868e-04, -1.35515e-05, 1.26799e-07),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-170.588, 0.8, (1.8061, 40.92)),  # 1
        (5.417, 2.5, None),
        (11.124, 1.17, (1.94595, 17.98)),
        (26.213, d4, None),
        (0.0, 0.3, None),  # 5: stop
        (4.583, 1.86, (1.59201, 67.02)),
        (-23.511, 0.1, None),
        (7.514, 1.42, (2.10225, 16.8)),
        (4.164, d9, None),
        (36.252, 1.0, (1.68893, 31.07)),  # 10
        (33.205, d11, None),
        (-20.0, 0.8, (1.52542, 55.78)),
        (-23.25, 0.1, None),
        (-100.0, 1.68, (1.52542, 55.78)),
        (-9.013, d15, None),  # 15
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.32, None),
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
