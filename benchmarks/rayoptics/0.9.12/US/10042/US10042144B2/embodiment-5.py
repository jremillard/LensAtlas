"""US10042144B2/embodiment-5: zoom lens, 13 elements, 15.45 to 72.8 mm, f/2.48 to 5.09. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d3, d9, d17, d20, d22, d24
    1: (15.45, 2.48, 41.36, 0.85, 26.42, 3.0, 3.14, 5.26, 7.0),
    2: (33.94, 3.86, 21.84, 6.52, 8.48, 7.89, 2.5, 3.25, 16.51),
    3: (72.8, 5.09, 10.58, 29.28, 0.4, 10.84, 4.56, 2.5, 24.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.66711e-05, -9.13915e-08, 3.40042e-10, 0.0),
    11: (0.0, 3.7195e-05, -4.77987e-07, 0.0, 0.0),
    16: (0.0, 1.86746e-04, 1.60647e-06, 2.38978e-08, 0.0),
    18: (0.0, -3.87605e-05, 3.91886e-07, -2.34568e-09, 0.0),
    24: (0.0, -2.3664e-05, 1.74635e-07, -1.8112e-09, 9.12312e-12),
}  # fmt: skip


def rows(d3, d9, d17, d20, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.618, 1.4, (1.92286, 18.9)),  # 1
        (44.589, 5.6, (1.7725, 49.6)),
        (348.313, d3, None),
        (182.095, 1.1, (1.83481, 42.7)),
        (15.581, 7.85, None),  # 5
        (-45.701, 0.9, (1.72916, 54.7)),
        (125.993, 0.1, None),
        (35.33, 2.8, (1.95906, 17.5)),
        (148.05, d9, None),
        (14.728, 3.5, (1.7433, 49.3)),  # 10
        (28.062, 0.47, None),
        (10.873, 3.0, (1.497, 81.5)),
        (60.677, 0.6, (1.84666, 23.8)),
        (15.166, 1.92, None),
        (18.861, 2.0, (1.55332, 71.7)),  # 15
        (110.482, 1.4, None),
        (0.0, d17, None),  # 17: stop
        (-394.854, 0.8, (1.85135, 40.1)),
        (17.895, 1.2, (1.80809, 22.8)),
        (29.636, d20, None),  # 20
        (32.931, 3.8, (1.6968, 55.5)),
        (-23.845, d22, None),
        (-21.112, 1.2, (1.85135, 40.1)),
        (-118.987, d24, None),
        (0.0, 1.2, (1.51633, 64.1)),  # 25
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.1)),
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
