"""US11009677B2/embodiment-5: zoom lens, 13 elements, 5.3 to 116.24 mm, f/1.65 to 3.71. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d23
    1: (5.3, 1.65, 37.02, 0.6, 32.91, 7.4, 2.28, 2.59),
    2: (42.11, 3.3, 5.43, 26.29, 7.22, 1.99, 7.39, 2.88),
    3: (116.24, 3.71, 1.97, 32.72, 0.8, 0.6, 2.18, 9.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.00022, 3.53051e-05, -1.5645e-08, 1.22554e-09, 2.84487e-12),
    16: (0.0, -3.97087e-05, 3.01712e-07, 0.0, 0.0),
    20: (-1.01598, -2.00732e-05, 5.16624e-06, -2.87861e-07, 7.18814e-09),
    21: (-4933.94, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.793, 1.5, (1.85478, 24.8)),  # 1
        (32.157, 7.07, (1.497, 81.5)),
        (8505.273, 0.15, None),
        (34.163, 4.35, (1.83481, 42.7)),
        (135.413, d5, None),  # 5
        (75.847, 0.9, (1.91082, 35.3)),
        (8.994, 5.22, None),
        (-97.809, 0.7, (1.7725, 49.6)),
        (66.752, 1.46, None),
        (-28.734, 0.65, (1.7725, 49.6)),  # 10
        (40.867, 0.15, None),
        (24.68, 2.2, (1.95906, 17.5)),
        (-138.158, d13, None),
        (0.0, d14, None),  # 14: stop
        (11.179, 5.44, (1.6935, 53.2)),  # 15
        (71.548, 4.97, None),
        (18.513, 0.6, (1.85478, 24.8)),
        (6.163, 3.1, (1.48749, 70.2)),
        (12.264, 0.86, None),
        (7.247, 2.77, (1.58313, 59.4)),  # 20
        (274.136, d21, None),
        (-73.757, 0.5, (1.83481, 42.7)),
        (11.592, d23, None),
        (15.883, 2.59, (1.60342, 38)),
        (-22.174, 3.16, None),  # 25
        (0.0, 1.72, (1.514, 70)),
        (0.0, 2.0, None),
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
