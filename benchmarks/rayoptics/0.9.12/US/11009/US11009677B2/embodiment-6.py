"""US11009677B2/embodiment-6: zoom lens, 12 elements, 5.82 to 92.67 mm, f/1.65 to 3.71. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d22
    1: (5.82, 1.65, 34.51, 0.6, 30.03, 7.05, 3.2, 2.37),
    2: (37.58, 3.3, 6.08, 23.98, 6.65, 2.49, 6.92, 3.21),
    3: (92.67, 3.71, 2.47, 29.83, 0.8, 0.6, 2.87, 9.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.96028, 1.12763e-04, -4.29822e-07, 2.31898e-09, -2.16112e-11),
    19: (2.0409, -4.06858e-04, -3.07141e-06, -2.94341e-07, 0.0),
    20: (0.0, -4.64468e-04, -5.34166e-06, -1.30014e-07, -4.26132e-09),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.554, 1.5, (1.85478, 24.8)),  # 1
        (31.892, 6.24, (1.497, 81.5)),
        (-1430.851, 0.15, None),
        (32.623, 4.08, (1.83481, 42.7)),
        (125.937, d5, None),  # 5
        (93.123, 0.9, (1.91082, 35.3)),
        (9.582, 4.25, None),
        (161.981, 0.7, (1.83481, 42.7)),
        (40.045, 2.02, None),
        (-25.529, 0.65, (1.7725, 49.6)),  # 10
        (54.54, 0.15, None),
        (26.867, 2.14, (1.95906, 17.5)),
        (-115.524, d13, None),
        (0.0, d14, None),  # 14: stop
        (10.995, 4.65, (1.6935, 53.2)),  # 15
        (-664.633, 4.23, None),
        (8.362, 0.6, (1.95906, 17.5)),
        (5.39, 3.47, None),
        (12.333, 3.3, (1.4971, 81.6)),
        (-15.714, d20, None),  # 20
        (-62.746, 0.5, (1.95375, 32.3)),
        (13.837, d22, None),
        (20.647, 1.89, (2.001, 29.1)),
        (-43.59, 3.08, None),
        (0.0, 1.72, (1.51633, 64.1)),  # 25
        (0.0, 2.0, None),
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
