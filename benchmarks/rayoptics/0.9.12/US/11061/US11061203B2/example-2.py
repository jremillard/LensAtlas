"""US11061203B2/example-2: zoom lens, 12 elements, 12.21 to 47.63 mm, f/1.75 to 4. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d22
    1: (12.21, 1.75, 41.36, 49.0, 2.94, 2.73, 9.09),
    2: (24.27, 2.87, 23.89, 26.0, 12.51, 22.61, 2.64),
    3: (47.63, 4.0, 12.72, 3.0, 42.45, 13.72, 4.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -7.26616e-06, 8.82597e-09, -3.76146e-11, 0.0, 0.0),
    9: (0.0, 3.29007e-06, 1.07738e-08, -4.05256e-11, -9.6282e-14, 4.28769e-16),
}  # fmt: skip


def rows(d6, d15, d17, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (200.063, 2.0, (1.83481, 42.7)),  # 1
        (21.268, 13.17, None),
        (-40.215, 1.5, (1.48749, 70.2)),
        (682.578, 2.46, None),
        (69.659, 2.54, (1.89286, 20.4)),  # 5
        (387.657, d6, None),
        (0.0, 0.71, None),  # 7: stop
        (35.502, 5.79, (1.58313, 59.4)),
        (-57.306, 1.0, None),
        (16.439, 5.07, (1.48749, 70.2)),  # 10
        (45.314, 1.0, (1.56732, 42.8)),
        (14.436, 3.82, None),
        (83.34, 1.0, (1.90366, 31.3)),
        (23.068, 5.64, (1.497, 81.5)),
        (-31.39, d15, None),  # 15
        (-46.384, 1.0, (1.497, 81.5)),
        (75.034, d17, None),
        (21.655, 4.54, (1.83481, 42.7)),
        (66.936, 1.2, (1.68893, 31.1)),
        (17.04, 2.35, None),  # 20
        (27.225, 5.84, (1.497, 81.5)),
        (-64.216, d22, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 5.35, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
