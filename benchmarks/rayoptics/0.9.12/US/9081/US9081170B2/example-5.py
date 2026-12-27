"""US9081170B2/example-5: zoom lens, 14 elements, 3.8 to 38 mm, f/1.8 to 3. RayOptics 0.9.12.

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
    1: (3.8, 1.8, 38.29, 0.75, 20.5, 6.99, 1.0, 3.44, 2.63),
    2: (9.19, 2.7, None, 9.38, 11.87, 4.37, 3.61, 4.98, 1.1),
    3: (38.0, 3.0, None, 20.25, 1.0, 0.85, 7.14, 3.53, 2.54),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.244751, -5.41742e-06, 1.9785e-06, -2.30153e-09),
    13: (0.0659512, -1.47161e-04, 9.78187e-07, -9.44541e-09),
    14: (-0.94093, 2.5877e-04, 7.41386e-07, 0.0),
    25: (-0.754322, 2.90418e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d21, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.252, 1.0, (1.84666, 23.9)),  # 1
        (28.235, 3.69, (1.60311, 60.6)),
        (-421.23, 0.15, None),
        (25.162, 2.36, (1.7725, 49.6)),
        (80.633, d5, None),  # 5
        (-256.896, 0.6, (1.85135, 40.1)),
        (6.697, 2.98, None),
        (-15.481, 0.5, (1.713, 53.9)),
        (44.791, 0.45, None),
        (19.628, 1.27, (1.95906, 17.5)),  # 10
        (-785.96, d11, None),
        (0.0, d12, None),  # 12: stop
        (8.711, 3.24, (1.58313, 59.4)),
        (-24.414, 1.83, None),
        (43.414, 0.55, (1.80518, 25.4)),  # 15
        (7.625, 0.42, None),
        (9.549, 2.77, (1.59282, 68.6)),
        (-14.997, d18, None),
        (-91.684, 0.6, (1.804, 46.6)),
        (7.561, 0.86, (1.95906, 17.5)),  # 20
        (10.629, d21, None),
        (10.009, 0.5, (2.00272, 19.3)),
        (6.053, 3.48, (1.804, 46.6)),
        (-32.19, d24, None),
        (-7.288, 0.7, (1.68893, 31.1)),  # 25
        (-9.804, 0.7, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 0.4, None),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
