"""US8792047B2/example-7: zoom lens, 13 elements, 3.6 to 340 mm, f/3.5 to 9. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21, d24
    1: (3.6, 3.5, 42.12, 0.5, 29.12, 17.55, 2.28, 2.85, 9.65),
    2: (14.51, 5.0, 14.95, 20.5, 9.42, 2.6, 2.57, 7.32, 21.03),
    3: (340.0, 9.0, 0.65, 79.15, 1.17, 0.0, 11.94, 37.74, 1.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (92734.2, 3.81002e-05, -3.08623e-07, 9.42749e-10, 0.0),
    7: (-0.101331, 2.19036e-05, 1.40543e-06, -2.72919e-08, 0.0),
    13: (-0.0851411, -1.17522e-04, -1.30376e-07, -2.15967e-08, 2.62605e-10),
    14: (-34.9998, -2.57554e-05, -4.66479e-07, 0.0, 0.0),
    19: (-1.12299, 1.68053e-06, 6.56435e-07, 1.63883e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (110.42, 0.5, (1.883, 40.8)),  # 1
        (49.37, 6.95, (1.59282, 68.6)),
        (-1197.279, 0.18, None),
        (46.135, 4.25, (1.43875, 94.9)),
        (219.343, d5, None),  # 5
        (3857.846, 0.5, (1.883, 40.8)),
        (8.384, 5.38, None),
        (-37.53, 0.5, (1.7725, 49.6)),
        (26.886, 0.2, None),
        (18.126, 2.0, (2.00178, 19.3)),  # 10
        (104.14, d11, None),
        (0.0, d12, None),  # 12: stop
        (10.094, 3.0, (1.55332, 71.7)),
        (-75.681, 1.46, None),
        (26.802, 0.5, (1.64769, 33.8)),  # 15
        (10.724, 0.37, None),
        (13.612, 0.5, (1.7432, 49.3)),
        (7.503, 3.45, (1.456, 90.3)),
        (-36.264, d19, None),
        (51.283, 0.5, (1.51633, 64.1)),  # 20
        (16.483, d21, None),
        (24.725, 2.4, (1.7859, 44.2)),
        (-29.675, 0.5, (1.92286, 18.9)),
        (-86.407, d24, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 25
        (0.0, 0.5, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
