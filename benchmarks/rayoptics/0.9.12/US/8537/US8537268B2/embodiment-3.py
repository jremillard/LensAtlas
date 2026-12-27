"""US8537268B2/embodiment-3: zoom lens, 8 elements, 4.65 to 10.322 mm, f/2.48 to 3.5. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d9, d14, d16, d18
    1: (4.6502, 2.48, 49.1915, 23.3667, 2.9646, 4.1966, 2.55, 0.878357),
    2: (6.9287, 2.87, None, 10.9098, 2.9961, 5.3215, 3.7255, 0.883357),
    3: (10.322, 3.5, None, 3.9002, 1.9334, 8.586, 4.4744, 0.858672),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.22698, 1.07714e-04, 8.55227e-07, -5.06893e-09, 5.51366e-11, 0.0),
    3: (0.0, -3.13513e-05, 1.0807e-07, 0.0, 0.0, 0.0),
    5: (-0.638079, -3.99372e-06, -5.89749e-06, 4.15242e-07, -1.7789e-08, 0.0),
    11: (0.0, -5.90024e-04, 1.0702e-05, -1.90848e-06, 1.19941e-07, 0.0),
    16: (0.0, 6.48889e-05, 2.05259e-05, -2.2374e-06, 9.49245e-08, -1.48319e-09),
}  # fmt: skip


def rows(d4, d9, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (250.0, 2.018, (1.68966, 53)),  # 1
        (6.734, 5.75, None),
        (13.795, 1.594, (1.99537, 20.7)),
        (19.277, d4, None),
        (7.866, 1.573, (1.8047, 41)),  # 5
        (-45.606, 0.704, None),
        (-268.86, 0.829, (1.835, 43)),
        (382.849, 0.441, (1.80518, 25.5)),
        (6.888, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (8.049, 2.65, (1.68863, 52.8)),
        (-12.766, 0.3, None),
        (36.015, 0.7, (1.72825, 28.3)),
        (6.552, d14, None),
        (12.088, 2.3, (1.51443, 63.3)),  # 15
        (-244.813, d16, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d18, None),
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
