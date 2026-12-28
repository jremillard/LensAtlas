"""US9952446B2/example-7: zoom lens, 14 elements, 17.44 to 86.29 mm, f/1.85 to 2.47. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d20, d23
    1: (17.44, 1.85, 9.76, 2.19, 13.45, 2.74, 4.23),
    2: (58.1, 2.22, 2.96, 11.77, 3.87, 5.48, 1.5),
    3: (86.29, 2.47, 1.99, 14.16, 1.48, 0.99, 5.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0648237, -4.87956e-05, 4.98814e-08, -1.98583e-10),
    15: (0.0, 8.28321e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d20, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.621, 5.5, (1.48749, 70.2)),  # 1
        (-262.608, 0.15, None),
        (26.993, 5.0, (1.497, 81.5)),
        (73.966, 10.15, None),
        (25.972, 4.0, (1.48749, 70.2)),  # 5
        (-237.764, 1.2, (1.85478, 24.8)),
        (27.643, d7, None),
        (54.786, 0.7, (2.001, 29.1)),
        (9.218, 3.05, None),
        (-9.185, 0.7, (1.7725, 49.6)),  # 10
        (18.217, 1.6, (1.95906, 17.5)),
        (-37.555, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (12.404, 3.4, (1.6935, 53.2)),
        (-33.298, 0.15, None),  # 15
        (10.31, 2.8, (1.48749, 70.2)),
        (149.183, 0.8, (2.00069, 25.5)),
        (8.616, 1.65, None),
        (15.457, 2.4, (1.6516, 58.5)),
        (-29.305, d20, None),  # 20
        (45.802, 2.4, (1.85478, 24.8)),
        (-10.686, 0.6, (1.91082, 35.3)),
        (12.831, d23, None),
        (11.784, 2.0, (1.804, 46.6)),
        (491.9, 2.02, None),  # 25
        (0.0, 2.34, (1.51633, 64.1)),
        (0.0, 3.28, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
