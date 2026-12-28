"""US7940473B2/example-4: zoom lens, 12 elements, 5.18 to 81.78 mm, f/1.66 to 3.3. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d23, d28
    1: (5.18, 1.66, 30.1, 0.6, 26.892, 6.886, 8.059, 0.908216),
    2: (26.28, 2.87, 6.51, 19.479, 8.013, 2.15, 12.795, 0.906199),
    3: (81.78, 3.3, 2.1, 26.112, 1.38, 10.644, 4.301, 0.900513),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.857, 8.33e-05, 6.18e-08, 8.86e-09, 5.77e-12),
    16: (0.0541, 7.49e-08, 1.63e-09, 0.0, 0.0),
    19: (-1.57, -1.72e-04, -5.33e-08, -5.82e-08, 0.0),
    20: (-11.9, 5.56e-07, 2.44e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.534, 1.6, (1.84666, 23.8)),  # 1
        (30.254, 6.0, (1.60311, 60.6)),
        (-181.323, 0.2, None),
        (24.529, 3.3, (1.713, 53.9)),
        (52.679, d5, None),  # 5
        (75.4, 0.75, (1.883, 40.8)),
        (6.824, 2.092, None),
        (36.855, 0.7, (1.84666, 23.8)),
        (16.925, 1.575, None),
        (-28.26, 0.65, (1.7725, 49.6)),  # 10
        (28.114, 0.108, None),
        (15.271, 1.8, (1.92286, 18.9)),
        (-194.27, d13, None),
        (0.0, 2.051, None),  # 14: stop
        (10.607, 3.17, (1.6935, 53.2)),  # 15
        (43.216, 3.099, None),
        (81.313, 0.75, (1.84666, 23.8)),
        (13.505, 0.455, None),
        (15.17, 2.4, (1.58313, 59.4)),
        (-143.843, d20, None),  # 20
        (18.438, 3.08, (1.63854, 55.4)),
        (-15.365, 0.6, (1.84666, 23.8)),
        (-34.828, d23, None),
        (0.0, 0.7, (1.514, 70)),
        (0.0, 0.7, (1.51633, 64.1)),  # 25
        (0.0, 1.154, None),
        (0.0, 0.7, (1.49, 70)),
        (0.0, d28, None),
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
