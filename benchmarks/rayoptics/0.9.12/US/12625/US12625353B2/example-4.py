"""US12625353B2/example-4: zoom lens, 10 elements, 14.41 to 29.1 mm, f/4.1 to 6.33. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19
    1: (14.41, 4.1, 43.63, 18.51, 1.85, 25.0),
    2: (20.14, 5.05, None, 9.99, 1.0, 34.37),
    3: (29.1, 6.33, None, 1.47, 5.8, 38.09),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.18307e-04, -1.14848e-06, -2.66019e-10),
    4: (0.0, 5.70551e-05, -1.50977e-06, 0.0),
    18: (0.0, -1.8666e-04, -6.94419e-07, -3.40874e-08),
    19: (0.0, -2.06765e-04, -6.51244e-07, -2.70431e-08),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (82.262, 1.0, (1.72916, 54.7)),  # 1
        (9.985, 5.4, None),
        (-35.385, 2.5, (1.5311, 55.9)),
        (-755.464, 2.44, None),
        (46.902, 1.64, (1.85478, 24.8)),  # 5
        (488.012, d6, None),
        (-168.032, 2.24, (1.48749, 70.2)),
        (-40.753, 2.0, None),
        (0.0, 2.0, None),  # 9: stop
        (19.791, 3.74, (1.6393, 44.9)),  # 10
        (-17.793, 1.0, (1.95375, 32.3)),
        (-76.638, 7.22, None),
        (24.497, 1.0, (1.8515, 40.8)),
        (10.262, 4.36, (1.497, 81.5)),
        (-25.52, d15, None),  # 15
        (36.329, 0.8, (1.6968, 55.5)),
        (14.592, 2.26, None),
        (36.106, 2.6, (1.5311, 55.9)),
        (1223.907, d19, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
