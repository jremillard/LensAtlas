"""US9952446B2/example-1: zoom lens, 13 elements, 17.86 to 85.85 mm, f/1.85 to 2.47. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d18, d21
    1: (17.86, 1.85, 9.54, 2.54, 18.63, 2.28, 4.01),
    2: (45.54, 2.03, 3.77, 13.84, 7.33, 3.25, 3.04),
    3: (85.85, 2.47, 2.0, 19.67, 1.51, 1.47, 4.82),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.336653, -4.89021e-05, 5.99943e-07, -2.26933e-09, 2.62646e-11),
    15: (0.0, 1.25621e-04, 1.19175e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d18, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.161, 4.7, (1.48749, 70.2)),  # 1
        (-182.207, 0.15, None),
        (26.543, 4.9, (1.497, 81.5)),
        (69.879, 8.69, None),
        (17.054, 5.0, (1.48749, 70.2)),  # 5
        (114.666, 1.0, (1.8061, 33.3)),
        (14.915, d7, None),
        (51.297, 0.6, (1.83481, 42.7)),
        (9.031, 4.6, None),
        (-12.251, 0.5, (1.48749, 70.2)),  # 10
        (14.567, 1.3, (1.85478, 24.8)),
        (389.773, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (13.353, 3.5, (1.6935, 53.2)),
        (-25.58, 1.76, None),  # 15
        (109.64, 0.6, (1.85478, 24.8)),
        (7.9, 4.5, (1.6968, 55.5)),
        (-19.963, d18, None),
        (164.928, 2.2, (1.94595, 18)),
        (-9.878, 0.5, (1.91082, 35.3)),  # 20
        (8.406, d21, None),
        (12.81, 2.6, (1.48749, 70.2)),
        (-16.683, 2.0, None),
        (0.0, 2.34, (1.51633, 64.1)),
        (0.0, 3.29, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
