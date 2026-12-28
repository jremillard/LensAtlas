"""US8792047B2/example-2: zoom lens, 13 elements, 4.42 to 125.99 mm, f/3.5 to 5.98. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d20, d22, d25
    1: (4.42, 3.5, 37.01, 0.78, 29.71, 8.9, 2.15, 4.7, 7.03),
    2: (15.43, 5.1, 14.09, 15.73, 10.3, 1.1, 8.47, 5.47, 10.65),
    3: (125.99, 5.98, 1.76, 56.38, 0.93, 0.51, 10.63, 12.64, 6.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.178888, -4.01546e-06, 1.73083e-06, 1.75668e-08, 2.62605e-10),
    14: (-66.7199, 1.2746e-04, 3.44802e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (101.721, 1.3, (1.8061, 33.3)),  # 1
        (44.521, 4.58, (1.497, 81.5)),
        (-554.834, 0.18, None),
        (43.808, 3.44, (1.60311, 60.6)),
        (224.609, d5, None),  # 5
        (132.874, 0.7, (1.83481, 42.7)),
        (8.358, 4.65, None),
        (-32.141, 0.55, (1.7725, 49.6)),
        (26.5, 0.2, None),
        (16.536, 1.99, (1.92286, 18.9)),  # 10
        (79.59, d11, None),
        (0.0, d12, None),  # 12: stop
        (9.519, 3.03, (1.55332, 71.7)),
        (-67.52, 2.3, None),
        (24.912, 0.55, (1.64769, 33.8)),  # 15
        (8.916, 0.28, None),
        (12.394, 0.5, (1.84666, 23.9)),
        (9.266, 1.9, (1.51633, 64.1)),
        (-29.706, 0.3, None),
        (0.0, d20, None),  # 20
        (-39.092, 0.7, (1.48749, 70.2)),
        (12.666, d22, None),
        (17.121, 2.88, (1.83481, 42.7)),
        (-22.608, 0.45, (1.94595, 18)),
        (-64.627, d25, None),  # 25
        (0.0, 0.6, (1.51633, 64.1)),
        (0.0, 1.01, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
