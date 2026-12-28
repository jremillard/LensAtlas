"""US8107171B2/embodiment-5: zoom lens, 12 elements, 5 to 68.25 mm, f/2.81 to 6.09. RayOptics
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
    1: (5.0, 2.81, 38.44, 0.77, 15.75, 0.9, 0.97, 8.66),
    2: (19.47, 4.43, 11.27, 10.33, 3.45, 3.05, 3.81, 16.16),
    3: (68.25, 6.09, 3.22, 23.12, 0.67, 5.01, 22.48, 8.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.05658, 7.06913e-04, 2.3977e-05, -8.48244e-07, 4.56287e-08),
    12: (-2.03441, 1.3342e-04, -6.93158e-06, 2.29951e-06, -1.67742e-07),
    13: (107.246, 1.3584e-04, -4.17686e-06, 2.16787e-06, -1.60151e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.098, 0.9, (1.84666, 23.9)),  # 1
        (28.596, 2.5, (1.497, 81.5)),
        (863.149, 0.2, None),
        (29.894, 1.95, (1.6968, 55.5)),
        (179.501, d5, None),  # 5
        (657.168, 1.0, (1.85135, 40.1)),
        (5.851, 2.49, None),
        (-24.233, 0.6, (1.804, 46.6)),
        (18.877, 0.2, None),
        (10.867, 1.4, (1.94595, 18)),  # 10
        (47.319, d11, None),
        (8.081, 1.4, (1.58313, 59.4)),
        (-64.258, 0.92, None),
        (0.0, 1.48, None),  # 14: stop
        (14.608, 0.6, (1.94595, 18)),  # 15
        (7.956, 0.47, None),
        (32.856, 1.45, (1.60311, 60.6)),
        (-10.086, d18, None),
        (-25.588, 0.5, (1.5924, 68.3)),
        (33.781, d20, None),  # 20
        (17.34, 2.0, (1.6968, 55.5)),
        (-56.56, 0.6, (1.76182, 26.5)),
        (-385.476, d23, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.4, None),  # 25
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
