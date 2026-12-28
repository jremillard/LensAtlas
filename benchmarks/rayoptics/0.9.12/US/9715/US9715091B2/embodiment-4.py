"""US9715091B2/embodiment-4: zoom lens, 26 elements, 8.9 to 1024.5 mm, f/1.8 to 5.3. RayOptics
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
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d10, d17, d24, d27, d50
    1: (8.9, 1.8, 31.72, 2.74, 280.68, 1.15, 3.0, 11.990119),
    2: (90.0, 1.8, 3.49, 152.94, 104.25, 4.95, 25.42, 11.992595),
    3: (1024.5, 5.3, 0.31, 199.14, 2.0, 83.43, 3.0, 12.011141),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-4155620.0, 9.64938e-07, -2.11065e-10, 4.00855e-13),
    19: (-76.3858, 1.91972e-07, 2.39994e-11, 3.29461e-16),
    25: (2.26047, -9.56035e-08, -2.25528e-11, 1.13017e-14),
}  # fmt: skip


def rows(d10, d17, d24, d27, d50):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (5793.014, 6.0, (1.834, 37.2)),  # 1
        (342.037, 2.32, None),
        (349.174, 26.52, (1.43387, 95.1)),
        (-605.233, 26.73, None),
        (325.511, 20.05, (1.43387, 95.1)),  # 5
        (-3616.038, 0.25, None),
        (256.834, 19.77, (1.43387, 95.1)),
        (2109.25, 1.2, None),
        (212.141, 14.0, (1.497, 81.5)),
        (398.858, d10, None),  # 10
        (16798.456, 2.2, (2.0033, 28.3)),
        (69.079, 8.47, None),
        (-91.374, 1.4, (1.883, 40.8)),
        (53.825, 10.48, (1.95906, 17.5)),
        (-72.949, 1.94, None),  # 15
        (-52.818, 1.6, (1.90366, 31.3)),
        (137.854, d17, None),
        (140.805, 9.33, (1.59282, 68.6)),
        (-462.549, 0.5, None),
        (161.166, 10.8, (1.59282, 68.6)),  # 20
        (-184.359, 0.2, None),
        (113.121, 2.5, (1.80518, 25.4)),
        (56.598, 14.32, (1.43875, 94.9)),
        (-1547.77, d24, None),
        (159.862, 3.5, (1.6668, 33)),  # 25
        (90.866, 8.06, (1.64, 60.1)),
        (-2232.092, d27, None),
        (0.0, 2.91, None),  # 28: stop
        (-106.28, 1.4, (1.816, 46.6)),
        (34.71, 0.2, None),  # 30
        (31.646, 6.16, (1.80809, 22.8)),
        (734.917, 5.53, None),
        (-72.897, 1.4, (1.883, 40.8)),
        (140.432, 22.72, None),
        (-90.869, 1.8, (1.64, 60.1)),  # 35
        (194.274, 2.92, (1.84666, 23.8)),
        (159.905, 3.03, None),
        (1087.633, 6.23, (1.48749, 70.2)),
        (-47.445, 0.2, None),
        (-169.196, 1.6, (1.883, 40.8)),  # 40
        (54.346, 9.62, (1.497, 81.5)),
        (-39.224, 0.2, None),
        (1288.478, 7.48, (1.54814, 45.8)),
        (-37.788, 1.6, (1.883, 40.8)),
        (-92.434, 0.2, None),  # 45
        (54.608, 9.8, (1.48749, 70.2)),
        (-69.816, 14.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, d50, None),  # 50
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
