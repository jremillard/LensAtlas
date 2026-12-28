"""US8228616B2/embodiment-7: zoom lens, 17 elements, 4.1 to 73.79 mm, f/1.66 to 2.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d27, d32
    1: (4.1, 1.66, 36.46, 1.08, 48.8, 15.43, 5.73),
    2: (17.31, 2.34, 9.92, 27.13, 14.49, 11.77, 9.39),
    3: (73.79, 2.88, 2.35, 41.04, 3.62, 15.31, 5.85),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (-6.32778, 0.0, 5.08166e-05, 0.0, -1.39488e-07, 0.0, 1.00493e-09, 0.0, 6.98611e-12, 0.0, -7.19687e-14),
    23: (4.97293, 1.91897e-05, 0.0, -2.33419e-06, 0.0, 4.62859e-09, 0.0, 1.96521e-10, 0.0, -1.27217e-12, 0.0),
    24: (-4.13196, -7.07759e-06, 0.0, -3.18077e-06, 0.0, 1.82115e-08, 0.0, 1.44327e-13, 0.0, 0.0, 0.0),
    28: (-0.225949, 0.0, 5.64041e-06, 0.0, -1.36625e-07, 0.0, 7.85093e-10, 0.0, 3.21153e-12, 0.0, 0.0),
    29: (-8.72366, 0.0, 1.22591e-05, 0.0, -1.41122e-07, 0.0, 1.11956e-09, 0.0, 1.31947e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d27, d32):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (226.284, 3.0, (1.84666, 23.9)),  # 1
        (71.021, 1.34, None),
        (89.027, 7.87, (1.59319, 67.9)),
        (-568.836, 0.2, None),
        (53.728, 8.61, (1.497, 81.5)),  # 5
        (579.078, 0.2, None),
        (49.831, 4.55, (1.83481, 42.7)),
        (97.586, d8, None),
        (137.274, 1.15, (2.00069, 25.5)),
        (11.435, 3.72, None),  # 10
        (105.887, 1.0, (1.864, 40.6)),
        (24.086, 2.68, None),
        (-36.643, 0.85, (1.7725, 49.6)),
        (34.414, 1.11, None),
        (29.286, 3.1, (1.94595, 18)),  # 15
        (-61.107, d16, None),
        (0.0, 2.73, None),  # 17: stop
        (99.257, 0.8, (1.883, 40.8)),
        (14.675, 4.2, (1.84666, 23.9)),
        (-24.423, 0.12, None),  # 20
        (-21.964, 0.8, (2.0033, 28.3)),
        (63.452, 4.75, None),
        (47.331, 3.6, (1.58313, 59.4)),
        (-25.969, 0.2, None),
        (-150.82, 2.0, (1.48749, 70.2)),  # 25
        (-31.447, 0.8, (1.80518, 25.4)),
        (-151.578, d27, None),
        (31.694, 3.6, (1.58313, 59.4)),
        (-44.157, 0.2, None),
        (81.993, 0.9, (1.92286, 18.9)),  # 30
        (27.616, 3.5, (1.51633, 64.1)),
        (-38.896, d32, None),
        (0.0, 0.8, (1.5242, 60)),
        (0.0, 2.43, (1.544, 70)),
        (0.0, 1.5, None),  # 35
        (0.0, 20.0, (1.58913, 61.1)),
        (0.0, 0.5, (1.49831, 65.1)),
        (0.0, 0.5, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
