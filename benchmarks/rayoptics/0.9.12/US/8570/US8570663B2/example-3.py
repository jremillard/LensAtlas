"""US8570663B2/example-3: zoom lens, 12 elements, 4.49 to 132.47 mm, f/1.44 to 4.6. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d19, d22
    1: (4.49, 1.44, 33.76, 0.6, 26.4, 11.75, 11.2),
    2: (43.47, 2.74, 3.95, 20.77, 6.23, 4.31, 18.64),
    3: (89.44, 3.45, 1.92, 24.46, 2.54, 12.35, 10.59),
    4: (132.47, 4.6, 1.3, 25.2, 1.8, 19.1, 3.84),
}

ASPHERES = {  # surface: K, A4, A5, ... A11
    16: (-1.03526, 0.0, 8.04291e-07, 0.0, 5.49169e-08, 0.0, -7.95157e-10, 0.0, 1.59096e-12),
    17: (-15.6411, 0.0, 5.6809e-06, 0.0, -5.19224e-08, 0.0, 0.0, 0.0, 0.0),
    20: (0.0409148, -6.34315e-05, 0.0, -1.71996e-07, 0.0, -2.89251e-10, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.34, 1.25, (2.00069, 25.5)),  # 1
        (30.07, 5.85, (1.497, 81.5)),
        (176.956, 0.15, None),
        (31.963, 4.42, (1.59522, 67.7)),
        (197.84, 0.1, None),  # 5
        (26.575, 2.12, (1.59522, 67.7)),
        (43.716, d7, None),
        (49.443, 0.45, (2.001, 29.1)),
        (5.843, 3.17, None),
        (-18.179, 0.4, (1.91082, 35.3)),  # 10
        (43.885, 0.12, None),
        (13.4, 2.42, (1.95906, 17.5)),
        (-21.705, 0.4, (1.91082, 35.3)),
        (46.734, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (10.759, 4.79, (1.6935, 53.2)),
        (-37.365, 0.1, None),
        (28.102, 0.55, (2.001, 29.1)),
        (10.77, d19, None),
        (16.499, 3.98, (1.55332, 71.7)),  # 20
        (-12.41, 0.5, (1.94595, 18)),
        (-17.197, d22, None),
        (0.0, 3.0, (1.51633, 64.1)),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
