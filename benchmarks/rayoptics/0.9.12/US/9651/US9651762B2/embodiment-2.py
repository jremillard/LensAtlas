"""US9651762B2/embodiment-2: zoom lens, 15 elements, 9.76 to 170.79 mm, f/2.88 to 3.9. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d22, d25
    1: (9.76, 2.88, 36.48, 0.84, 57.87, 31.05, 1.49, 2.0),
    2: (100.07, 3.77, 4.68, 47.97, 10.75, 10.58, 7.77, 16.19),
    3: (170.79, 3.9, 2.75, 55.01, 3.7, 10.37, 11.94, 12.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (-4.44096, 4.94109e-05, -1.63714e-07, 5.5929e-10, -1.3399e-12, 1.01262e-16),
    18: (0.0, 2.45721e-06, 7.6787e-09, -9.71622e-11, 0.0, 0.0),
    23: (0.392497, -6.7271e-06, -9.73779e-09, 1.29738e-11, -6.26947e-14, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d22, d25):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (248.37, 2.5, (1.8061, 33.3)),  # 1
        (77.675, 10.28, (1.497, 81.5)),
        (-698.008, 0.17, None),
        (91.618, 6.01, (1.497, 81.5)),
        (537.755, 0.17, None),  # 5
        (67.91, 6.71, (1.59522, 67.7)),
        (334.797, d7, None),
        (289.89, 1.6, (1.95375, 32.3)),
        (21.335, 6.84, None),
        (-49.095, 1.0, (1.76385, 48.5)),  # 10
        (60.883, 0.3, None),
        (37.288, 3.58, (1.95906, 17.5)),
        (-194.245, 2.22, None),
        (-31.321, 1.0, (1.497, 81.5)),
        (92.054, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (20.928, 6.64, (1.55332, 71.7)),
        (-104.991, 7.51, None),
        (54.978, 0.8, (1.8061, 33.3)),
        (18.179, 3.5, None),  # 20
        (37.606, 3.0, (1.497, 81.5)),
        (155.488, d22, None),
        (25.68, 6.27, (1.55332, 71.7)),
        (-30.406, 0.8, (1.8061, 33.3)),
        (-58.389, d25, None),  # 25
        (249.113, 0.8, (1.497, 81.5)),
        (20.12, 24.19, None),
        (19.958, 3.22, (1.497, 81.5)),
        (147.512, 3.0, None),
        (0.0, 3.5, (1.51633, 64.1)),  # 30
        (0.0, 2.02, None),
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
