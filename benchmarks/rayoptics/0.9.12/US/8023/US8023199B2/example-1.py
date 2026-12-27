"""US8023199B2/example-1: zoom lens, 7 elements, 3.74 to 21.56 mm, f/2.88 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (3.74, 2.88, 52.515, 21.65, 2.06, 3.68),
    2: (9.8, 4.66, None, 6.69, 10.21, 3.19),
    3: (21.56, 6.0, None, 1.5, 24.3, 2.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.99446e-05, -9.63628e-07, 2.04237e-10, 0.0),
    2: (-3.135, 6.09572e-05, 8.29447e-06, -1.60404e-07, 7.16869e-10),
    3: (0.0, -6.39964e-04, 8.67632e-06, -6.0302e-08, 0.0),
    4: (0.0, -4.71619e-04, 5.19991e-06, -4.06136e-08, 0.0),
    6: (0.084, -6.35142e-04, 6.90448e-05, -1.20381e-05, 7.546e-07),
    7: (0.0, 1.97786e-04, 7.07487e-05, -1.13387e-05, 8.32015e-07),
    14: (0.0, 1.15151e-03, -1.30691e-05, 2.68138e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-33.0, 0.7, (1.883, 40.76)),  # 1
        (7.781, 2.5, None),
        (27.495, 1.9, (2.1022, 16.8)),
        (-416.858, d4, None),
        (0.0, 0.3, None),  # 5: stop
        (5.479, 1.8, (1.61881, 63.85)),
        (-28.056, 0.3, None),
        (7.138, 1.75, (1.57099, 50.8)),
        (-23.817, 0.6, (1.90366, 31.32)),
        (4.123, 0.8, None),  # 10
        (9.992, 1.1, (1.531, 55.6)),
        (54.381, d12, None),
        (-15.353, 1.3, (1.883, 40.76)),
        (-7.372, d14, None),
        (0.0, 0.4, (1.51633, 64.14)),  # 15
        (0.0, 0.4, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.36, None),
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
