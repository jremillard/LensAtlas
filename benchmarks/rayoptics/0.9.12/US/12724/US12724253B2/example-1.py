"""US12724253B2/example-1: zoom lens, 11 elements, 3.62 to 17.81 mm, f/1.44 to 2.58. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19
    1: (3.62, 1.44, 56.26, 30.63, 0.96, 0.98),
    2: (9.96, 2.19, None, 8.04, 2.18, 9.71),
    3: (17.81, 2.58, None, 1.31, 8.9, 12.94),
}

ASPHERES = {  # surface: K, A4
    8: (-1.57466, 0.0),
    9: (0.0, 5.62163e-05),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.527, 0.93, (1.59522, 67.7)),  # 1
        (11.379, 5.79, None),
        (-27.255, 0.67, (1.72916, 54.7)),
        (13.849, 0.2, None),
        (14.878, 2.22, (1.95906, 17.5)),  # 5
        (34.667, d6, None),
        (0.0, 0.1, None),  # 7: stop
        (13.773, 5.1, (1.55332, 71.7)),
        (-36.742, 0.17, None),
        (16.256, 3.33, (1.95375, 32.3)),  # 10
        (-26.737, 0.6, (1.85478, 24.8)),
        (9.491, 4.2, None),
        (15.713, 0.6, (1.85478, 24.8)),
        (12.031, 4.66, (1.59522, 67.7)),
        (-17.062, d15, None),  # 15
        (-17.547, 0.82, (1.95906, 17.5)),
        (-13.209, 1.16, None),
        (-10.722, 0.6, (1.6727, 32.1)),
        (-29.412, d19, None),
        (9.948, 0.88, (1.8919, 37.1)),  # 20
        (12.792, 2.61, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.0, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
