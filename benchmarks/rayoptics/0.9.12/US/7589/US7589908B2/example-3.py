"""US7589908B2/example-3: zoom lens, 11 elements, 4.67 to 68.2 mm, f/1.85 to 3.3. RayOptics 0.9.12.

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
    1: (4.67, 1.85, 29.86, 0.7, 19.02, 8.02, 4.59),
    2: (22.19, 2.95, 6.89, 14.25, 5.47, 3.27, 9.34),
    3: (68.2, 3.3, 2.25, 19.01, 0.7, 10.75, 1.86),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.205475, -5.07587e-05, -6.8714e-07, 1.11739e-08),
    13: (-63.2108, 6.09935e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.914, 1.15, (1.84666, 23.9)),  # 1
        (21.357, 4.9, (1.60311, 60.6)),
        (-798.513, 0.18, None),
        (20.011, 3.05, (1.6968, 55.5)),
        (57.339, d5, None),  # 5
        (53.625, 0.7, (1.883, 40.8)),
        (5.288, 2.25, None),
        (-17.244, 0.6, (1.788, 47.4)),
        (14.154, 0.6, None),
        (11.629, 1.4, (1.92286, 18.9)),  # 10
        (108.219, d11, None),
        (9.466, 2.8, (1.58313, 59.4)),
        (-54.703, 1.2, None),
        (0.0, 2.1, None),  # 14: stop
        (52.536, 0.6, (1.80518, 25.4)),  # 15
        (9.082, 0.3, None),
        (14.702, 1.6, (1.6968, 55.5)),
        (-40.832, d18, None),
        (13.434, 2.0, (1.6968, 55.5)),
        (-15.798, 0.55, (1.80518, 25.4)),  # 20
        (-72.463, d21, None),
        (0.0, 1.5, (1.51633, 64.1)),
        (0.0, 1.76, None),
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
