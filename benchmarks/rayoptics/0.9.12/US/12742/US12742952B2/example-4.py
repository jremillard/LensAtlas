"""US12742952B2/example-4: zoom lens, 21 elements, 20 to 50 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d13, d20, d23, d25
    1: (20.0, 2.8, 49.24, 1.4, 27.55, 3.22, 19.88),
    2: (35.0, 2.8, 33.54, 32.07, 2.5, 9.07, 8.41),
    3: (50.0, 2.8, 24.89, 46.95, 1.3, 1.3, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.46115e-06, 9.22179e-10, -2.83217e-12, 4.02836e-15, -3.14659e-18, 1.3001e-21, -2.20972e-25),
    25: (0.0, 3.51579e-06, 2.91886e-10, 1.72212e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d13, d20, d23, d25):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (140.631, 2.5, (1.788, 47.4)),  # 1
        (32.127, 22.27, None),
        (-100.348, 1.8, (1.76385, 48.5)),
        (63.071, 14.38, None),
        (102.236, 6.66, (1.84666, 23.8)),  # 5
        (-683.65, 1.5, None),
        (-712.237, 6.88, (1.497, 81.5)),
        (-85.591, 12.43, None),
        (100.739, 1.7, (1.84666, 23.8)),
        (45.367, 14.71, (1.497, 81.5)),  # 10
        (-71.355, 0.2, None),
        (67.922, 4.78, (1.618, 63.3)),
        (174.918, d13, None),
        (142.466, 1.1, (1.603, 65.4)),
        (51.304, 2.19, None),  # 15
        (130.629, 1.1, (1.804, 46.5)),
        (26.164, 3.74, (1.7783, 23.9)),
        (60.029, 5.22, None),
        (-41.502, 1.1, (1.76385, 48.5)),
        (-90.207, d20, None),  # 20
        (0.0, 2.5, None),  # 21: stop
        (-133.987, 1.4, (1.43875, 94.7)),
        (315.711, d23, None),
        (45.595, 4.14, (1.79952, 42.2)),
        (322.587, d25, None),  # 25
        (58.226, 4.31, (1.552, 70.7)),
        (-502.728, 3.5, None),
        (84.037, 1.2, (2.001, 29.1)),
        (33.108, 9.61, (1.43875, 94.7)),
        (-47.53, 0.45, None),  # 30
        (66.004, 8.4, (1.8081, 22.8)),
        (-37.368, 1.2, (2.001, 29.1)),
        (281.976, 0.2, None),
        (64.942, 1.1, (2.001, 29.1)),
        (22.286, 5.63, (1.497, 81.5)),  # 35
        (47.955, 2.1, None),
        (32.521, 4.36, (1.497, 81.5)),
        (65.368, 20.0, None),
        (0.0, 2.8, (1.51633, 64.1)),
        (0.0, 27.18, None),  # 40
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
    # From surface 38, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[37:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
