"""US8208205B2/embodiment-7: zoom lens, 5 elements, 5.15 to 14.61 mm, f/3.2 to 5.76. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.15, 3.2, 36.99, 10.34, 8.6, 0.99833),
    2: (9.88, 4.47, 21.44, 3.44, 12.68, 1.000593),
    3: (14.61, 5.76, 14.87, 1.0, 16.77, 1.006109),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.253301, 9.92721e-05, 5.19371e-05, -5.81921e-06, 1.07282e-07),
    3: (0.0, 3.41177e-04, 1.35873e-05, -1.29493e-06, 2.3739e-08),
    5: (0.0, -5.67773e-03, -5.52175e-04, -2.99405e-05, -6.66912e-06),
    6: (0.0, -7.61783e-03, -5.14016e-04, 0.0, 0.0),
    10: (0.0, 5.43558e-03, 4.75192e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-123.12, 1.0, (1.864, 40.6)),  # 1
        (4.844, 1.6, None),
        (10.481, 1.5, (2.0196, 21.5)),
        (28.36, d4, None),
        (4.77, 1.2, (1.55332, 71.7)),  # 5: stop
        (8.968, 0.1, None),
        (7.476, 1.2, (1.59201, 67)),
        (-6.99, 0.1, None),
        (43.381, 0.5, (1.7552, 27.5)),
        (6.181, d10, None),  # 10
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d12, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
