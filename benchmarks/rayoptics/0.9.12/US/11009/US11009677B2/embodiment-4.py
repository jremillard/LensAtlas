"""US11009677B2/embodiment-4: zoom lens, 12 elements, 5.59 to 111.32 mm, f/1.65 to 3.71. RayOptics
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
    1: (5.59, 1.65, 35.59, 0.6, 31.12, 8.71, 3.64, 2.29),
    2: (41.49, 3.3, 5.51, 24.86, 6.86, 2.77, 7.2, 4.66),
    3: (111.32, 3.71, 2.06, 30.92, 0.8, 0.6, 2.13, 11.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.81706, 1.16204e-04, -3.41002e-07, 2.78569e-09, -2.52586e-11),
    19: (1.71952, -3.7865e-04, -2.30365e-06, -2.77238e-07, 0.0),
    20: (0.0, -4.27918e-04, -4.22893e-06, -1.44521e-07, -3.21495e-09),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (62.287, 1.5, (1.85478, 24.8)),  # 1
        (31.387, 6.47, (1.497, 81.5)),
        (2420.837, 0.15, None),
        (33.323, 4.05, (1.83481, 42.7)),
        (133.479, d5, None),  # 5
        (93.497, 0.9, (1.91082, 35.3)),
        (9.721, 4.15, None),
        (68.486, 0.7, (1.83481, 42.7)),
        (30.058, 2.2, None),
        (-28.558, 0.65, (1.7725, 49.6)),  # 10
        (40.568, 0.15, None),
        (24.011, 2.25, (1.95906, 17.5)),
        (-197.202, d13, None),
        (0.0, d14, None),  # 14: stop
        (10.748, 4.69, (1.6935, 53.2)),  # 15
        (208.118, 4.12, None),
        (8.327, 0.6, (1.95906, 17.5)),
        (5.452, 3.73, None),
        (12.52, 3.39, (1.4971, 81.6)),
        (-15.578, d20, None),  # 20
        (-43.451, 0.5, (1.95375, 32.3)),
        (14.78, d22, None),
        (20.158, 2.09, (2.001, 29.1)),
        (-41.776, 2.64, None),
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
