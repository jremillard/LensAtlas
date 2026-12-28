"""US8107171B2/embodiment-1: zoom lens, 12 elements, 5.12 to 68.25 mm, f/3.21 to 6.08. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (5.12, 3.21, 37.59, 0.95, 15.79, 1.9, 2.51, 5.52),
    2: (17.53, 4.62, 12.51, 11.54, 4.21, 2.57, 3.39, 12.48),
    3: (68.25, 6.08, 3.2, 25.33, 0.71, 3.04, 18.85, 5.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.12918, 7.09263e-04, 1.64697e-05, -3.81294e-07, 1.794016e-08),
    12: (-1.22101, 4.95648e-05, 7.55352e-06, 3.03893e-06, -1.83896e-07),
    13: (-136.363, 9.00236e-07, 2.00697e-05, 2.2007e-06, -1.36759e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.198, 0.9, (1.84666, 23.9)),  # 1
        (28.488, 2.5, (1.497, 81.5)),
        (539.546, 0.2, None),
        (27.858, 1.95, (1.6968, 55.5)),
        (130.634, d5, None),  # 5
        (-142.993, 1.03, (1.85135, 40.1)),
        (5.724, 2.27, None),
        (-32.718, 0.6, (1.804, 46.6)),
        (20.754, 0.2, None),
        (10.63, 1.4, (1.94595, 18)),  # 10
        (41.156, d11, None),
        (7.79, 1.4, (1.58313, 59.4)),
        (-42.498, 0.92, None),
        (0.0, 1.48, None),  # 14: stop
        (14.621, 0.6, (1.94595, 18)),  # 15
        (7.752, 0.51, None),
        (38.232, 1.45, (1.60311, 60.6)),
        (-10.112, d18, None),
        (-22.588, 0.5, (1.48749, 70.2)),
        (23.874, d20, None),  # 20
        (15.072, 2.0, (1.6968, 55.5)),
        (-42.895, 0.6, (1.72825, 28.5)),
        (240.459, d23, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.9, None),  # 25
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
