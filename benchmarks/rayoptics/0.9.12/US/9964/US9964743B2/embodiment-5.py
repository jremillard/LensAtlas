"""US9964743B2/embodiment-5: zoom lens, 13 elements, 3.7 to 11.23 mm, f/2.4 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d9, d16, d21, d24
    1: (3.7, 2.4, 39.02, 0.59, 59.84, 13.36, 11.6),
    2: (48.35, 5.0, 3.55, 39.51, 13.21, 7.04, 25.63),
    3: (300.0, 8.0, 0.57, 49.24, 0.98, 33.16, 2.01),
    4: (11.23, 3.0, 14.96, 20.05, 28.31, 18.43, 18.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (-0.267885, 1.89521e-05, -2.11711e-06, -2.06948e-08),
    18: (3.11262, 9.08108e-05, -3.24308e-06, 0.0),
    22: (3.39379, -3.28828e-05, -7.93695e-07, 0.0),
}  # fmt: skip


def rows(d9, d16, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (73.639, 1.25, (2.00069, 25.5)),  # 1
        (52.722, 6.37, (1.43875, 94.9)),
        (235.373, 0.15, None),
        (81.729, 2.9, (1.497, 81.5)),
        (169.291, 0.1, None),  # 5
        (49.225, 3.88, (1.497, 81.5)),
        (112.026, 0.1, None),
        (52.778, 2.98, (1.59522, 67.7)),
        (98.951, d9, None),
        (51.734, 0.45, (2.04976, 27.1)),  # 10
        (9.4, 5.53, None),
        (-45.393, 0.4, (1.91082, 35.3)),
        (21.681, 0.12, None),
        (18.338, 4.56, (1.95906, 17.5)),
        (-15.743, 0.4, (2.001, 29.1)),  # 15
        (88.03, d16, None),
        (18.36, 2.31, (1.58313, 59.4)),
        (-32.28, 0.7, None),
        (0.0, 3.4, None),  # 19: stop
        (229.121, 0.55, (1.85478, 24.8)),  # 20
        (26.082, d21, None),
        (28.278, 1.89, (1.55332, 71.7)),
        (-13.787, 0.5, (1.85478, 24.8)),
        (-20.216, d24, None),
        (0.0, 1.44, (1.515, 70)),  # 25
        (0.0, 3.8, None),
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
