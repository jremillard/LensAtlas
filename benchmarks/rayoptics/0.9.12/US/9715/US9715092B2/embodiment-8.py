"""US9715092B2/embodiment-8: zoom lens, 11 elements, 1.67 to 8.32 mm, f/1.6 to 3.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d9, d17, d19
    1: (1.67, 1.6, None, 0.5, 25.26, 1.5, 1.66),
    2: (2.76, 1.86, None, 0.56, 13.04, 3.63, 2.76),
    3: (8.32, 3.5, 27.71, 0.62, 1.5, 7.59, 15.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.235887, -7.55418e-05, -3.32982e-07, 8.59163e-09, -1.45109e-10),
    12: (0.0, 1.12583e-04, -6.22943e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d9, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.936, 1.1, (1.788, 47.4)),  # 1
        (11.68, 4.46, None),
        (34.847, 0.75, (1.788, 47.4)),
        (7.299, 8.22, None),
        (-21.543, 0.45, (1.755, 52.3)),  # 5
        (28.56, d6, None),
        (27.485, 0.45, (1.497, 81.5)),
        (14.534, 1.6, (1.95906, 17.5)),
        (49.301, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (12.493, 6.0, (1.6935, 53.2)),
        (-40.391, 2.3, None),
        (39.19, 0.4, (1.84666, 23.8)),
        (9.077, 2.96, (1.497, 81.5)),
        (-14.975, 0.15, None),  # 15
        (440.811, 1.05, (1.497, 81.5)),
        (-32.689, d17, None),
        (-29.587, 0.7, (1.7725, 49.6)),
        (-305.083, d19, None),
        (14.495, 2.09, (1.497, 81.5)),  # 20
        (-38.318, 2.0, None),
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.5, None),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
