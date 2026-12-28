"""US11803042B2/example-1: zoom lens, 13 elements, 24.72 to 101.85 mm, f/4.11 to 7.31. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d2, d8, d19, d21, d23, d25
    1: (24.72, 4.11, 38.84, 1.44, 24.94, 2.5, 15.04, 1.16, 11.12),
    2: (66.67, 6.18, 17.98, 19.55, 4.11, 3.87, 13.66, 2.75, 34.65),
    3: (101.85, 7.31, 11.99, 32.15, 0.7, 4.03, 13.5, 19.87, 35.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -1.57463e-04, 1.04871e-06, -1.26019e-09, -4.88195e-11, 2.09933e-13),
    23: (0.0, -1.4514e-04, 1.09597e-06, -5.39275e-09, 6.43335e-12, 1.24146e-14),
}  # fmt: skip


def rows(d2, d8, d19, d21, d23, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.962, 6.4, (1.60311, 60.6)),  # 1
        (421.715, d2, None),
        (142.374, 1.2, (1.90366, 31.3)),
        (15.994, 8.29, None),
        (-85.062, 1.0, (1.60311, 60.6)),  # 5
        (30.559, 0.17, None),
        (24.88, 4.9, (1.84666, 23.9)),
        (162.207, d8, None),
        (25.551, 2.3, (1.90366, 31.3)),
        (0.0, 0.82, None),  # 10
        (16.661, 4.5, (1.60311, 60.6)),
        (-40.41, 0.7, (1.90366, 31.3)),
        (14.796, 3.21, None),
        (0.0, 1.82, None),  # 14: stop
        (23.294, 0.7, (1.91082, 35.3)),  # 15
        (13.732, 4.0, (1.60311, 60.6)),
        (-56.31, 0.8, None),
        (30.833, 1.9, (1.60311, 60.6)),
        (0.0, d19, None),
        (42.206, 0.7, (1.91082, 35.3)),  # 20
        (16.989, d21, None),
        (-51.498, 2.0, (1.5311, 55.9)),
        (-800.0, d23, None),
        (144.43, 3.6, (1.84666, 23.9)),
        (-116.569, d25, None),  # 25
        (0.0, 1.5, (1.51633, 64.1)),
        (0.0, 1.12, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
