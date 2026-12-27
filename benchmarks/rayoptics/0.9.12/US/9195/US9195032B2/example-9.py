"""US9195032B2/example-9: zoom lens, 9 elements, 4.59 to 17.63 mm, f/2.06 to 4.93. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d19
    1: (4.59, 2.06, 42.325, 18.66, 3.75, 3.0, 1.68),
    2: (8.91, 3.26, None, 10.75, 2.55, 12.91, 0.89),
    3: (17.63, 4.93, None, 1.6, 4.4, 20.39, 0.71),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.93489e-05, -1.29158e-07, -1.16334e-08, 1.41556e-10),
    2: (-0.473, -1.8245e-04, 1.42535e-06, -8.24347e-08, 8.35344e-10),
    8: (-0.198, -1.03246e-04, 3.49289e-07, 6.10872e-09, 0.0),
    9: (0.0, 1.80453e-04, 1.17049e-07, 7.5942e-09, 0.0),
    16: (0.0, 7.72531e-04, -3.8726e-05, 8.88557e-07, 0.0),
    17: (0.0, 8.16286e-04, -4.32734e-05, 1.88065e-06, -9.19886e-08),
    18: (0.0, -5.96735e-04, 1.42792e-05, -8.01527e-07, 0.0),
    19: (0.0, 8.74596e-04, -9.08054e-06, -5.08363e-07, 4.13678e-09),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-32.721, 0.7, (1.7432, 49.34)),  # 1
        (7.357, 2.6, None),
        (0.0, 9.6, (1.834, 37.18)),
        (0.0, 0.2, None),
        (22.486, 1.4, (1.94595, 17.94)),  # 5
        (42.781, d6, None),
        (0.0, 0.4, None),  # 7: stop
        (7.883, 2.36, (1.58313, 59.38)),
        (-62.774, 0.2, None),
        (8.552, 1.36, (1.51633, 64.14)),  # 10
        (10.233, 0.6, (1.84666, 23.78)),
        (5.693, 0.99, None),
        (18.839, 0.6, (1.64769, 33.79)),
        (7.921, 1.84, (1.58313, 59.38)),
        (-19.618, d15, None),  # 15
        (64.854, 0.6, (1.58313, 59.38)),
        (8.067, d17, None),
        (27.277, 2.52, (1.53071, 55.69)),
        (-7.888, d19, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 20
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
