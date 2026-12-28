"""US8134783B2/embodiment-1: zoom lens, 11 elements, 4.25 to 62.97 mm, f/1.85 to 3.09. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (4.25, 1.85, 27.88, 0.65, 19.58, 6.14, 6.77),
    2: (22.44, 2.76, 5.73, 14.91, 5.32, 2.25, 10.67),
    3: (62.97, 3.09, 2.05, 19.41, 0.82, 8.59, 4.33),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.885802, 3.56682e-05, -3.42001e-07, 5.21683e-09),
    17: (-0.0329557, -2.10744e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.859, 1.15, (1.84666, 26.8)),  # 1
        (20.643, 4.65, (1.603, 65.4)),
        (-520.777, 0.2, None),
        (19.644, 3.31, (1.6968, 55.5)),
        (61.808, d5, None),  # 5
        (48.145, 0.6, (1.883, 40.8)),
        (5.099, 2.3, None),
        (-22.405, 0.6, (1.7725, 49.6)),
        (12.593, 0.5, None),
        (10.103, 1.47, (1.92286, 18.9)),  # 10
        (50.485, d11, None),
        (10.014, 2.51, (1.58313, 59.4)),
        (-156.394, 1.4, None),
        (0.0, 2.3, None),  # 14: stop
        (35.107, 0.6, (1.84666, 23.8)),  # 15
        (9.989, 0.15, None),
        (11.008, 1.85, (1.58313, 59.4)),
        (-94.159, d18, None),
        (15.838, 1.73, (1.804, 46.6)),
        (-18.707, 0.55, (1.92286, 18.9)),  # 20
        (-54.476, d21, None),
        (0.0, 1.0, (1.51633, 64.1)),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
