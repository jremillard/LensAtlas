"""US9081170B2/example-1: zoom lens, 13 elements, 3.8 to 38 mm, f/1.8 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d21, d24
    1: (3.8, 1.8, 38.29, 0.75, 23.58, 10.21, 1.01, 3.57, 4.94),
    2: (9.64, 2.69, None, 10.79, 13.54, 6.82, 4.39, 6.19, 2.32),
    3: (38.0, 3.0, None, 21.83, 2.5, 2.3, 8.92, 4.88, 3.63),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.215687, 2.09137e-05, 1.80348e-06, 4.17042e-09),
    13: (-0.428454, -2.70765e-05, 1.26975e-06, -3.53158e-09),
    14: (10.0711, 2.66707e-04, 1.24774e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.289, 1.35, (1.84666, 23.9)),  # 1
        (29.899, 4.25, (1.60311, 60.6)),
        (2700.072, 0.18, None),
        (27.376, 2.59, (1.7725, 49.6)),
        (88.653, d5, None),  # 5
        (-8490.837, 0.8, (1.85135, 40.1)),
        (7.098, 3.38, None),
        (-16.926, 0.55, (1.6968, 55.5)),
        (30.226, 0.43, None),
        (18.25, 1.65, (1.94595, 18)),  # 10
        (503.407, d11, None),
        (0.0, d12, None),  # 12: stop
        (9.793, 4.32, (1.58313, 59.4)),
        (-26.668, 1.35, None),
        (83.519, 0.55, (1.76182, 26.5)),  # 15
        (8.613, 0.51, None),
        (10.71, 3.14, (1.59282, 68.6)),
        (-17.404, d18, None),
        (-24.9, 1.39, (1.92286, 18.9)),
        (-10.987, 0.65, (1.6968, 55.5)),  # 20
        (13.484, d21, None),
        (12.181, 0.5, (1.92286, 18.9)),
        (6.704, 3.1, (1.7725, 49.6)),
        (-48.434, d24, None),
        (0.0, 2.38, (1.51633, 64.1)),  # 25
        (0.0, 1.0, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
