"""US7982967B2/example-6: zoom lens, 11 elements, 4.4 to 30.51 mm, f/2.87 to 4.43. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d23, d25
    1: (4.4, 2.87, 38.4, 0.7, 37.5, 4.67, 4.39, 8.43, 0.997482),
    2: (12.45, 3.72, 17.29, 15.9, 14.14, 2.03, 5.08, 15.12, 0.997296),
    3: (125.8, 5.29, 1.76, 57.4, 1.77, 1.49, 26.19, 8.44, 1.006291),
    4: (5.6, 3.08, 34.67, 2.65, 29.97, 3.26, 4.71, 9.67, 1.001933),
    5: (30.51, 4.43, 7.24, 36.95, 4.26, 4.42, 7.38, 19.46, 1.007031),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.767825, -4.72209e-05, -1.75704e-07, -2.90762e-09),
    16: (10.7345, 4.03793e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (113.13, 1.7, (1.8061, 33.3)),  # 1
        (49.168, 5.3, (1.497, 81.5)),
        (-306.751, 0.2, None),
        (47.423, 4.0, (1.60311, 60.6)),
        (244.092, d5, None),  # 5
        (125.918, 1.0, (1.883, 40.8)),
        (9.205, 2.9, None),
        (28.888, 0.8, (1.7495, 35.3)),
        (15.498, 2.5, None),
        (-45.767, 0.7, (1.883, 40.8)),  # 10
        (60.35, 0.2, None),
        (18.906, 2.0, (1.94595, 18)),
        (150.721, d13, None),
        (0.0, d14, None),  # 14: stop
        (9.059, 3.0, (1.58313, 59.4)),  # 15
        (-36.715, 2.71, None),
        (27.438, 0.7, (1.84666, 23.9)),
        (8.346, 0.7, None),
        (50.721, 2.0, (1.48749, 70.2)),
        (-30.612, 0.3, None),  # 20
        (0.0, d21, None),
        (17.152, 2.0, (1.48749, 70.2)),
        (-3143.213, d23, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d25, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
