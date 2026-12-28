"""US8891180B2/example-1: zoom lens, 11 elements, 5.14 to 51.92 mm, f/3.62 to 5.34. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d22
    1: (5.14, 3.62, 33.57, 0.7, 22.85, 5.55, 5.83),
    2: (26.87, 5.15, 8.21, 18.67, 4.65, 3.76, 16.17),
    3: (91.96, 6.45, 2.41, 30.05, 0.1, 23.13, 6.34),
    4: (10.57, 4.33, 20.14, 6.87, 11.51, 5.33, 10.39),
    5: (51.92, 5.34, 4.27, 26.95, 2.47, 11.02, 12.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.00573745, -4.78728e-04, -1.47023e-05, 2.45877e-07, -3.61188e-08),
    14: (-9.934, 1.11861e-04, -5.24268e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.355, 0.7, (1.85478, 24.8)),  # 1
        (27.876, 2.8, (1.497, 81.5)),
        (186.575, 0.2, None),
        (30.333, 2.2, (1.6968, 55.5)),
        (124.611, d5, None),  # 5
        (131.6, 0.65, (1.804, 46.6)),
        (6.543, 3.75, None),
        (-17.777, 0.5, (1.6968, 55.5)),
        (55.432, 0.2, None),
        (15.111, 1.25, (1.95906, 17.5)),  # 10
        (45.565, d11, None),
        (20.0, 0.1, None),  # 12: stop
        (5.625, 2.2, (1.55332, 71.7)),
        (-25.277, 0.62, None),
        (14.271, 0.7, (1.8061, 33.3)),  # 15
        (4.838, 0.38, None),
        (7.477, 1.4, (1.48749, 70.2)),
        (17.169, 0.9, None),
        (0.0, d19, None),
        (18.33, 1.85, (1.7725, 49.6)),  # 20
        (-38.5, 0.5, (1.80518, 25.4)),
        (107.333, d22, None),
        (0.0, 1.0, (1.51633, 64.1)),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
