"""US9470904B2/example-2: zoom lens, 12 elements, 4.63 to 87.75 mm, f/3.61 to 6.96. RayOptics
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
    1: (4.63, 3.61, 40.59, 0.7, 16.72, 1.71, 2.41, 6.35),
    2: (20.99, 5.0, 10.5, 13.73, 4.12, 6.19, 3.75, 12.57),
    3: (87.75, 6.96, 2.49, 24.44, 0.45, 10.85, 15.48, 3.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.276265, -3.36198e-05, 7.15722e-05, -1.02976e-05, 6.45194e-07),
    13: (0.0, 5.50979e-04, 8.38511e-05, -1.42898e-05, 9.4181e-07),
    17: (0.0, 7.96626e-04, 6.2801e-05, -2.10515e-05, 1.50759e-06),
    18: (-6.21035, -5.18516e-04, 7.06929e-05, -1.56716e-05, 9.30629e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.869, 0.78, (1.84666, 23.9)),  # 1
        (24.881, 2.96, (1.497, 81.5)),
        (516.824, 0.13, None),
        (26.877, 2.02, (1.713, 53.9)),
        (128.894, d5, None),  # 5
        (288.793, 0.42, (1.883, 40.8)),
        (5.491, 2.88, None),
        (-19.224, 0.4, (1.804, 46.6)),
        (28.881, 0.1, None),
        (11.504, 1.29, (1.95906, 17.5)),  # 10
        (49.808, d11, None),
        (8.583, 1.3, (1.62263, 58.2)),
        (-29.609, 1.1, None),
        (0.0, 1.3, None),  # 14: stop
        (14.662, 0.5, (1.84666, 23.9)),  # 15
        (6.805, 0.47, None),
        (54.452, 1.4, (1.55332, 71.7)),
        (-10.055, d18, None),
        (-151.769, 0.4, (1.883, 40.8)),
        (26.078, d20, None),  # 20
        (15.946, 2.54, (1.7725, 49.6)),
        (-28.396, 0.5, (1.92286, 18.9)),
        (-77.555, d23, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.33, None),  # 25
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
