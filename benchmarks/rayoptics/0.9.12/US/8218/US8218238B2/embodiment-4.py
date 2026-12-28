"""US8218238B2/embodiment-4: zoom lens, 16 elements, 4.28 to 6.13 mm, f/1.66 to 1.72. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d25, d30
    1: (4.28, 1.66, 35.29, 0.85, 49.95, 15.75, 3.7),
    2: (23.03, 2.34, 7.49, 36.41, 14.39, 11.52, 7.93),
    3: (77.12, 2.88, 2.25, 48.26, 2.54, 13.77, 5.68),
    4: (7.86, 1.81, 21.08, 17.44, 33.35, 14.09, 5.35),
    5: (43.29, 2.65, 4.0, 43.52, 7.28, 11.34, 8.11),
    6: (6.13, 1.72, 26.31, 11.28, 39.52, 14.78, 4.67),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (-10.9079, 0.0, 5.97984e-05, 0.0, 3.44579e-08, 0.0, -3.61701e-10, 0.0, 1.53859e-12, 0.0, 3.22391e-13),
    21: (1.56706, -2.66035e-06, 0.0, -3.41203e-06, 0.0, 1.42072e-09, 0.0, -1.58415e-10, 0.0, -1.82717e-12, 0.0),
    22: (-6.59381, -1.75165e-05, 0.0, -5.20045e-06, 0.0, 3.76211e-08, 0.0, -5.37822e-10, 0.0, 0.0, 0.0),
    26: (-0.0708687, 0.0, 2.56548e-05, 0.0, -1.71741e-07, 0.0, 2.17766e-09, 0.0, 2.83959e-11, 0.0, 0.0),
    27: (-5.67683, 0.0, 4.28424e-05, 0.0, -1.94968e-07, 0.0, 2.51556e-09, 0.0, 3.35745e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d25, d30):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (318.192, 3.2, (1.84666, 23.9)),  # 1
        (81.838, 1.6, None),
        (103.621, 8.21, (1.59319, 67.9)),
        (-408.911, 0.2, None),
        (60.968, 8.25, (1.497, 81.5)),  # 5
        (410.702, 0.2, None),
        (55.573, 4.55, (1.8061, 40.9)),
        (116.205, d8, None),
        (55.879, 1.15, (2.00069, 25.5)),
        (11.21, 3.62, None),  # 10
        (66.922, 1.0, (1.804, 46.6)),
        (29.147, 2.78, None),
        (-23.575, 0.85, (1.7725, 49.6)),
        (31.599, 0.95, None),
        (29.879, 3.1, (1.94595, 18)),  # 15
        (-59.943, d16, None),
        (0.0, 2.73, None),  # 17: stop
        (1676.905, 0.8, (1.883, 40.8)),
        (18.255, 4.2, (1.84666, 23.9)),
        (91.81, 4.75, None),  # 20
        (41.727, 3.0, (1.58313, 59.4)),
        (-29.953, 0.2, None),
        (-78.632, 2.0, (1.48749, 70.2)),
        (-28.539, 0.8, (1.80518, 25.4)),
        (-96.23, d25, None),  # 25
        (31.021, 3.6, (1.58313, 59.4)),
        (-60.209, 0.2, None),
        (106.902, 0.9, (1.92286, 18.9)),
        (31.816, 3.5, (1.51633, 64.1)),
        (-34.404, d30, None),  # 30
        (0.0, 0.8, (1.5242, 60)),
        (0.0, 2.43, (1.544, 70)),
        (0.0, 1.5, None),
        (0.0, 20.0, (1.58913, 61.1)),
        (0.0, 0.5, (1.49831, 65.1)),  # 35
        (0.0, 0.65, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
