"""US8102605B2/example-2: zoom lens, 11 elements, 5.3 to 25.46 mm, f/2.88 to 5.15. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d11, d20, d22
    1: (5.3, 2.88, 41.24, 0.3, 15.82, 0.83, 7.8),
    2: (11.01, 3.8, 22.89, 5.17, 5.78, 2.77, 11.8),
    3: (25.46, 5.15, 10.35, 16.05, 2.79, 16.79, 10.17),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (1.71688, -6.19283e-04, -1.41082e-05, -1.16883e-06),
    14: (8.22852, 4.71779e-05, -1.1115e-05, -7.17419e-07),
}  # fmt: skip


def rows(d3, d11, d20, d22):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.811, 1.2, (2.14352, 23)),  # 1
        (19.27, 4.01, (1.7725, 49.6)),
        (66.677, d3, None),
        (34.364, 0.95, (1.883, 40.8)),
        (7.406, 3.3, None),  # 5
        (42.34, 0.9, (1.883, 40.8)),
        (10.36, 2.7, None),
        (-32.418, 0.8, (1.804, 46.6)),
        (216.555, 0.2, None),
        (18.19, 1.8, (1.94595, 18)),  # 10
        (258.918, d11, None),
        (0.0, 0.8, None),  # 12: stop
        (9.022, 2.2, (1.57135, 53)),
        (-23.672, 0.2, None),
        (7.989, 2.4, (1.48749, 70.2)),  # 15
        (34.505, 0.7, (2.00069, 25.5)),
        (6.376, 1.46, None),
        (-23.541, 1.2, (1.48749, 70.2)),
        (-8.88, 0.5, None),
        (0.0, d20, None),  # 20
        (13.348, 2.0, (1.48749, 70.2)),
        (112.18, d22, None),
        (0.0, 1.1, (1.51633, 64.1)),
        (0.0, 0.6, None),
        (0.0, 0.62, None),  # 25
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
