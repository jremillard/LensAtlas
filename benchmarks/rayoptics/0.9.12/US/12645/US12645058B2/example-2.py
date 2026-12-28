"""US12645058B2/example-2: zoom lens, 10 elements, 55.7 to 203.7 mm, f/5.1 to 7.24. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d6, d11, d15, d18
    1: (55.7, 5.1, 13.78, 16.02, 22.16, 2.91, 11.09, 29.61),
    2: (89.31, 6.05, 8.7, 30.32, 16.1, 1.02, 8.97, 39.68),
    3: (203.7, 7.24, 3.84, 56.47, 4.12, 1.0, 1.73, 58.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, 6.52836e-05, 1.80332e-07, -2.40292e-09, 3.90789e-11, -1.26282e-13),
}  # fmt: skip


def rows(d3, d6, d11, d15, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.531, 1.5, (1.91082, 35.2)),  # 1
        (33.042, 5.15, (1.497, 81.5)),
        (-301.422, d3, None),
        (-53.807, 0.8, (1.7725, 49.6)),
        (15.485, 2.23, (2.0509, 26.9)),  # 5
        (28.905, d6, None),
        (0.0, 0.38, None),  # 7: stop
        (21.214, 3.3, (1.48749, 70.2)),
        (-217.922, 6.03, None),
        (-19.999, 1.0, (1.84666, 23.9)),  # 10
        (-37.377, d11, None),
        (24.246, 3.39, (1.497, 81.5)),
        (-24.401, 2.49, None),
        (-39.7, 1.9, (1.5311, 55.9)),
        (-45.15, d15, None),  # 15
        (-642.141, 1.5, (1.89286, 20.4)),
        (-40.848, 0.7, (1.7725, 49.6)),
        (22.945, d18, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
