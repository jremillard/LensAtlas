"""US10656399B2/example-5: zoom lens, 21 elements, 4.85 to 173.42 mm, f/1.66 to 4. RayOptics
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
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d10, d18, d26, d31
    1: (4.85, 1.66, 34.35, 0.6, 42.45, 26.8, 5.63),
    2: (28.43, 2.84, None, 38.06, 12.07, 8.65, 16.7),
    3: (173.42, 4.0, None, 53.86, 1.15, 16.92, 3.56),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 5.94401e-05, -3.08338e-07, 2.85261e-10),
    20: (0.0, -1.84266e-05, -1.20098e-08, 0.0),
    21: (0.0, 3.02711e-05, -9.09733e-09, 0.0),
}  # fmt: skip


def rows(d10, d18, d26, d31):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (149.483, 1.46, (1.7725, 49.6)),  # 1
        (64.203, 9.0, (1.43875, 94.93)),
        (-547.013, 0.2, None),
        (1220.09, 1.0, (1.741, 52.64)),
        (70.964, 8.0, (1.43875, 94.93)),  # 5
        (-267.202, 0.1, None),
        (64.797, 6.61, (1.43875, 94.93)),
        (-455.598, 0.1, None),
        (46.412, 5.17, (1.55032, 75.5)),
        (132.392, d10, None),  # 10
        (900.702, 1.1, (1.85135, 40.1)),
        (8.116, 4.62, None),
        (-11.997, 0.52, (1.64, 60.08)),
        (71.545, 0.2, None),
        (30.965, 2.4, (1.92119, 23.96)),  # 15
        (-28.834, 1.02, None),
        (-14.153, 0.5, (1.43875, 94.93)),
        (-32.035, d18, None),
        (0.0, 1.1, None),  # 19: stop
        (26.308, 5.0, (1.497, 81.54)),  # 20
        (-25.546, 0.2, None),
        (120.0, 0.7, (1.7725, 49.6)),
        (40.0, 4.2, (1.43875, 94.93)),
        (-24.6, 0.4, None),
        (-41.272, 0.6, (1.72916, 54.68)),  # 25
        (55.656, d26, None),
        (32.169, 3.5, (1.43875, 94.93)),
        (-27.075, 0.1, None),
        (21.518, 3.15, (1.43875, 94.93)),
        (-26.046, 0.6, (1.834, 37.16)),  # 30
        (-230.434, d31, None),
        (27.145, 0.7, (1.816, 46.62)),
        (7.0, 3.39, (1.53172, 48.84)),
        (357.399, 0.8, None),
        (12.107, 0.8, (1.72916, 54.68)),  # 35
        (7.0, 2.5, (1.43875, 94.93)),
        (57.152, 2.17, None),
        (0.0, 2.12, (1.51633, 64.14)),
        (0.0, 0.4, None),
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
