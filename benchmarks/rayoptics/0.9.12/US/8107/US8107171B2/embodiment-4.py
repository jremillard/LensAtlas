"""US8107171B2/embodiment-4: zoom lens, 12 elements, 5.08 to 68.26 mm, f/2.94 to 6.09. RayOptics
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
    1: (5.08, 2.94, 37.8, 0.88, 15.81, 0.9, 0.97, 8.44),
    2: (23.62, 5.0, 9.28, 10.88, 2.19, 1.55, 1.31, 19.95),
    3: (68.26, 6.09, 3.22, 22.39, 0.72, 2.01, 25.09, 9.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.02378, 6.84596e-04, 1.5586e-05, -2.66856e-07, 2.3745e-08),
    12: (-2.08649, 2.15383e-04, -6.03047e-06, 2.3529e-06, -1.40192e-07),
    13: (110.745, 1.77179e-04, -2.7239e-06, 2.26783e-06, -1.31392e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.583, 0.9, (1.84666, 23.9)),  # 1
        (28.322, 2.5, (1.497, 81.5)),
        (729.82, 0.2, None),
        (26.701, 1.95, (1.6968, 55.5)),
        (146.721, d5, None),  # 5
        (-467.408, 1.03, (1.85135, 40.1)),
        (5.837, 2.39, None),
        (-28.474, 0.6, (1.804, 46.6)),
        (18.155, 0.2, None),
        (10.617, 1.4, (1.94595, 18)),  # 10
        (44.585, d11, None),
        (7.918, 1.4, (1.58313, 59.4)),
        (-77.474, 0.92, None),
        (0.0, 1.48, None),  # 14: stop
        (14.846, 0.6, (1.94595, 18)),  # 15
        (7.926, 0.44, None),
        (31.075, 1.45, (1.60311, 60.6)),
        (-9.535, d18, None),
        (-20.11, 0.5, (1.497, 81.5)),
        (31.122, d20, None),  # 20
        (17.648, 2.0, (1.6968, 55.5)),
        (-45.634, 0.6, (1.72825, 28.5)),
        (468.233, d23, None),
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
