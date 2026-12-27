"""US9588324B2/example-16: zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d19, d23
    1: (12.4, 1.8, 45.89, 0.5, 5.13, 10.6, 1.21, 10.0),
    2: (21.04, 2.2, None, 8.88, 3.68, 5.1, 1.04, 16.56),
    3: (35.71, 2.42, None, 16.4, 3.5, 0.85, 0.5, 26.36),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.12228e-05, -3.01217e-09, -4.98725e-11),
    5: (0.0, -1.11534e-05, 8.30052e-08, 0.0),
    9: (0.0, 1.95366e-05, 1.35081e-07, 0.0),
    12: (0.0, -1.14615e-05, 1.46739e-08, 3.41441e-11),
    13: (0.0, 3.51478e-05, -4.11266e-08, 0.0),
    19: (0.0, 1.26189e-04, -1.5792e-07, 3.27032e-09),
    22: (0.0, -7.20692e-05, -8.40782e-08, 0.0),
    23: (0.0, -1.02605e-04, 2.38304e-07, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d19, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.968, 1.2, (1.92286, 20.88)),  # 1
        (31.467, 6.29, (1.72916, 54.68)),
        (214.592, d3, None),
        (193.367, 0.7, (1.85135, 40.1)),
        (11.616, 6.91, None),  # 5
        (-58.037, 0.7, (1.83481, 42.71)),
        (52.279, 3.46, (1.94595, 17.98)),
        (-40.732, d8, None),
        (-16.0, 0.7, (1.85135, 40.1)),
        (-33.17, d10, None),  # 10
        (0.0, 1.2, None),  # 11: stop
        (17.935, 6.55, (1.7432, 49.34)),
        (-42.043, 2.39, None),
        (37.515, 5.57, (1.58313, 59.38)),
        (-15.643, 0.7, (1.92286, 20.88)),  # 15
        (210.16, 0.68, None),
        (-2190.331, 0.7, (1.85135, 40.1)),
        (31.667, 5.98, (1.58313, 59.38)),
        (-16.363, d19, None),
        (-28.878, 3.95, (1.94595, 17.98)),  # 20
        (-18.301, 1.92, None),
        (-19.306, 0.8, (1.85135, 40.1)),
        (-89.476, d23, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 25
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
