"""US10908400B2/example-6: zoom lens, 9 elements, 2.41 to 14.26 mm, f/1.44 to 2.54. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d17
    1: (2.41, 1.44, 37.8, 0.82, 10.13, 5.88, 1.61),
    2: (8.28, 1.97, None, 8.56, 2.39, 3.7, 3.79),
    3: (14.26, 2.54, None, 9.95, 1.0, 1.52, 5.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -8.50359e-04, -2.41097e-06, -1.36176e-06, 8.44797e-08, -3.34219e-09),
    12: (0.0, 7.83595e-04, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.895, 3.25, (1.7725, 49.6)),  # 1
        (-142.878, 0.7, (1.95906, 17.5)),
        (108.644, d3, None),
        (108.363, 0.4, (2.001, 29.1)),
        (4.255, 2.29, None),  # 5
        (-8.593, 0.35, (1.91082, 35.3)),
        (57.441, 0.38, None),
        (18.727, 1.33, (1.95906, 17.5)),
        (-17.924, d9, None),
        (0.0, d10, None),  # 10: stop
        (5.121, 2.57, (1.55332, 71.7)),
        (-11.998, 0.15, None),
        (4.401, 2.09, (1.497, 81.5)),
        (40.127, 0.35, (2.001, 29.1)),
        (3.275, 0.49, None),  # 15
        (7.743, 1.31, (1.497, 81.5)),
        (-9.887, d17, None),
        (0.0, 1.1, (1.51633, 64.1)),
        (0.0, 1.8, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
