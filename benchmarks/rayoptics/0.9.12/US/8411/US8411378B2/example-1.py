"""US8411378B2/example-1: zoom lens, 11 elements, 6.06 to 23.5 mm, f/1.85 to 3.74. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d18
    1: (6.06, 1.85, 39.33, 30.23, 4.64, 3.66),
    2: (8.5, 2.04, None, 17.56, 6.36, 4.88),
    3: (11.9, 2.35, None, 9.28, 10.38, 5.82),
    4: (16.7, 2.76, None, 2.94, 16.01, 7.73),
    5: (23.5, 3.74, None, 1.73, 30.91, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.146, 4.02045e-05, 2.51202e-07, -1.6604e-09, -9.07767e-13),
    8: (-0.729, 2.3208e-05, 3.54887e-07, 0.0, 0.0),
    9: (0.0, 4.51977e-05, 3.40776e-07, 0.0, 0.0),
    15: (0.0, 2.11001e-05, -1.23026e-06, 0.0, 0.0),
    19: (0.0, -1.27345e-04, 1.79933e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d18):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.291, 1.3, (1.6935, 53.21)),  # 1
        (11.457, 4.65, None),
        (-91.23, 1.2, (1.883, 40.76)),
        (16.522, 2.89, None),
        (23.937, 2.5, (2.00069, 25.46)),  # 5
        (156.171, d6, None),
        (0.0, 0.34, None),  # 7: stop
        (14.471, 2.02, (1.7432, 49.34)),
        (113.908, 0.1, None),
        (8.37, 2.6, (1.7725, 49.6)),  # 10
        (16.442, 0.8, (1.7847, 26.29)),
        (6.111, 1.98, None),
        (-140.383, 0.7, (1.60342, 38.03)),
        (14.17, 2.39, (1.51633, 64.14)),
        (-17.56, d15, None),  # 15
        (26.031, 2.9, (1.72916, 54.68)),
        (-19.182, 0.7, (1.7552, 27.51)),
        (-109.567, d18, None),
        (30.351, 1.5, (1.58313, 59.38)),
        (39.738, 1.29, None),  # 20
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
