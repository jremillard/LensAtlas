"""US8184377B2/embodiment-4: zoom lens, 13 elements, 3.65 to 108 mm, f/2.87 to 5.76. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d23, d25
    1: (3.65, 2.87, 47.1, 0.7, 34.88, 7.78, 2.61, 1.36, 6.98),
    2: (7.07, 3.7, None, 7.53, 21.32, 2.89, 2.72, 5.38, 8.35),
    3: (19.95, 4.56, None, 27.32, 7.34, 2.71, 2.72, 9.31, 15.08),
    4: (108.0, 5.76, None, 54.61, 1.6, 2.38, 2.79, 22.64, 7.81),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (-2.37707, 1.61662e-04, -1.57508e-06, 0.0),
    15: (-0.351719, -9.49961e-06, -4.43262e-07, 5.01439e-09),
    16: (-10.0023, 1.75529e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (88.341, 1.4, (2.00069, 25.5)),  # 1
        (51.711, 4.76, (1.497, 81.5)),
        (-533.545, 0.15, None),
        (47.021, 3.21, (1.7725, 49.6)),
        (134.387, d5, None),  # 5
        (222.276, 1.0, (1.883, 40.8)),
        (9.418, 3.74, None),
        (33.065, 1.0, (1.8596, 40.4)),
        (9.308, 1.94, None),
        (24.992, 1.0, (1.48749, 70.2)),  # 10
        (18.144, 0.84, None),
        (16.663, 2.28, (1.92286, 18.9)),
        (75.945, d13, None),
        (0.0, d14, None),  # 14: stop
        (7.809, 2.51, (1.55332, 71.7)),  # 15
        (33.977, 3.17, None),
        (15.741, 0.7, (1.80518, 25.4)),
        (8.129, 0.42, None),
        (11.872, 2.28, (1.48749, 70.2)),
        (-10.484, d20, None),  # 20
        (-7.56, 0.55, (1.804, 46.6)),
        (78.309, 1.25, (1.48749, 70.2)),
        (-11.119, d23, None),
        (27.138, 1.7, (1.48749, 70.2)),
        (-33.257, d25, None),  # 25
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
