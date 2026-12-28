"""US9146388B2/example-3: zoom lens, 14 elements, 4.21 to 168 mm, f/1.8 to 4.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d13, d20, d23
    1: (4.21, 1.8, 35.5, 0.55, 45.42, 2.32, 2.01),
    2: (31.84, 2.7, 5.38, 27.68, 13.61, 6.03, 2.98),
    3: (168.0, 4.8, 1.02, 39.31, 1.6, 1.0, 8.39),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0364566, -3.7791e-05, 1.72584e-07, -2.71762e-10),
    16: (0.0, 2.06477e-04, 1.08219e-08, 0.0),
    20: (-1.22427, -2.64075e-05, 1.50935e-06, 0.0),
    26: (-12.598, 8.75991e-05, -1.15266e-06, 0.0),
}  # fmt: skip


def rows(d7, d13, d20, d23):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.218, 1.35, (2.00069, 25.5)),  # 1
        (38.736, 4.14, (1.43875, 94.9)),
        (303.565, 0.12, None),
        (45.53, 2.93, (1.497, 81.5)),
        (168.829, 0.12, None),  # 5
        (42.067, 2.42, (1.59522, 67.7)),
        (96.383, d7, None),
        (51.543, 0.5, (1.883, 40.8)),
        (7.156, 4.5, None),
        (-32.875, 0.4, (1.7725, 49.6)),  # 10
        (20.106, 0.2, None),
        (13.188, 1.27, (2.10205, 16.8)),
        (26.882, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (10.209, 4.24, (1.59522, 67.7)),  # 15
        (-88.284, 0.15, None),
        (11.962, 0.65, (2.103, 18.1)),
        (8.773, 1.43, None),
        (15.187, 3.63, (1.4971, 81.6)),
        (-16.532, d20, None),  # 20
        (-112.751, 0.93, (1.95906, 17.5)),
        (-14.577, 0.45, (1.883, 40.8)),
        (9.087, d23, None),
        (0.0, 8.0, (1.90366, 31.3)),
        (0.0, 1.5, None),  # 25
        (20.153, 2.56, (1.55332, 71.7)),
        (-7.972, 0.45, (1.94595, 18)),
        (-10.716, 4.97, None),
        (0.0, 1.44, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 30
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
