"""US8755126B2/embodiment-1: zoom lens, 26 elements, 8.7 to 1087.5 mm, f/1.85 to 5.65. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d10, d15, d18, d27
    1: (8.7, 1.85, 32.3, 2.79, 38.26, 247.59, 3.0),
    2: (100.0, 1.85, 3.15, 155.37, 8.55, 100.25, 27.46),
    3: (1087.5, 5.65, 0.29, 197.63, 20.9, 1.99, 71.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, 3.99513e-07, 5.77528e-11, -7.16919e-13, 1.49059e-15, -1.07142e-18),
    20: (-17.0392, -3.56784e-07, 2.16965e-10, -8.22372e-14, 2.58987e-17, -3.98128e-21),
    26: (115.185, 3.26764e-08, -1.57529e-10, -5.57145e-14, 9.2872e-17, -5.21195e-20),
}  # fmt: skip


def rows(d10, d15, d18, d27):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (7000.0, 6.0, (1.834, 37.2)),  # 1
        (357.549, 1.96, None),
        (356.531, 24.92, (1.43387, 95.1)),
        (-605.435, 26.02, None),
        (372.742, 19.72, (1.43387, 95.1)),  # 5
        (-1461.432, 0.25, None),
        (232.326, 19.14, (1.43387, 95.1)),
        (1031.534, 1.2, None),
        (206.041, 12.86, (1.497, 81.5)),
        (387.144, d10, None),  # 10
        (5024.881, 2.2, (2.0033, 28.3)),
        (48.879, 9.9, None),
        (-88.09, 1.4, (1.883, 40.8)),
        (61.315, 7.1, (1.95906, 17.5)),
        (-290.607, d15, None),  # 15
        (-111.199, 1.4, (1.834, 37.2)),
        (62.286, 4.26, (1.92286, 18.9)),
        (252.468, d18, None),
        (210.433, 12.69, (1.60311, 60.6)),
        (-144.212, 0.5, None),  # 20
        (105.583, 14.39, (1.497, 81.5)),
        (-276.431, 0.2, None),
        (105.463, 2.5, (1.84666, 23.8)),
        (55.594, 18.69, (1.43875, 94.9)),
        (-733.979, 0.41, None),  # 25
        (446.666, 5.73, (1.497, 81.5)),
        (-441.678, d27, None),
        (0.0, 2.02, None),  # 28: stop
        (-334.752, 1.4, (1.883, 40.8)),
        (78.766, 3.63, (1.84666, 23.8)),  # 30
        (-1049.387, 3.76, None),
        (-98.56, 1.85, (1.816, 46.6)),
        (75.729, 0.15, None),
        (37.018, 3.73, (1.80809, 22.8)),
        (85.092, 3.7, None),  # 35
        (-123.596, 1.58, (1.883, 40.8)),
        (82.08, 9.99, None),
        (0.0, 16.91, (1.59201, 67)),
        (0.0, 6.21, None),
        (-101.163, 5.88, (1.54814, 45.8)),  # 40
        (-44.989, 3.12, None),
        (-213.142, 3.07, (1.883, 40.8)),
        (35.976, 9.93, (1.51742, 52.4)),
        (-41.094, 0.2, None),
        (84.114, 7.32, (1.43875, 94.9)),  # 45
        (-29.006, 2.5, (1.883, 40.8)),
        (-129.349, 1.18, None),
        (168.024, 6.45, (1.54814, 45.8)),
        (-38.96, 14.45, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 50
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 10.0, None),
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
