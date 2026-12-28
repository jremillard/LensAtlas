"""US8649105B2/example-5: zoom lens, 12 elements, 5.13 to 5.87 mm, f/3.31 to 3.56. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d22, d24, d26
    1: (5.13, 3.31, 33.32, 0.6, 6.01, 14.35, 2.33, 6.15, 7.59),
    2: (11.92, 4.77, 18.01, 3.91, 3.51, 6.45, 10.24, 8.95, 4.79),
    3: (48.74, 5.74, 4.55, 14.73, 1.01, 0.18, 16.5, 8.7, 5.04),
    4: (36.08, 5.24, 6.13, 13.2, 1.26, 0.56, 16.13, 5.8, 7.95),
    5: (5.87, 3.56, 30.73, 0.85, 5.51, 12.93, 3.75, 7.0, 6.74),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.025613, -4.70562e-05, 0.0, 0.0),
    14: (-1.5662, 1.20103e-04, -1.26808e-06, 5.13438e-08),
    15: (20.0477, 4.31458e-05, 0.0, 0.0),
    19: (11.1736, -6.85687e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d22, d24, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.478, 1.0, (1.84666, 23.9)),  # 1
        (19.812, 4.0, (1.60311, 60.6)),
        (134.71, 0.1, None),
        (20.564, 2.5, (1.6968, 55.5)),
        (83.141, d5, None),  # 5
        (289.256, 0.8, (1.84954, 40.1)),
        (5.736, 3.8, None),
        (-11.857, 0.6, (1.883, 40.8)),
        (38.221, 0.1, None),
        (18.923, 1.8, (1.94595, 18)),  # 10
        (-33.26, d11, None),
        (0.0, 8.3, (1.834, 37.2)),
        (0.0, d13, None),
        (9.42, 2.3, (1.55332, 71.7)),
        (-49.606, 1.0, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (12.186, 0.7, (1.84666, 23.9)),
        (7.627, 0.7, None),
        (23.586, 2.0, (1.55332, 71.7)),
        (-7.223, 0.6, (1.7725, 49.6)),  # 20
        (-16.344, 0.35, None),
        (0.0, d22, None),
        (-22.182, 0.7, (1.48749, 70.2)),
        (69.843, d24, None),
        (15.144, 2.6, (1.48749, 70.2)),  # 25
        (-28.336, d26, None),
        (0.0, 1.0, (1.51633, 64.1)),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
