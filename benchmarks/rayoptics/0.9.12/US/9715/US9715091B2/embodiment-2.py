"""US9715091B2/embodiment-2: zoom lens, 27 elements, 8.9 to 890 mm, f/1.8 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 27

POSITIONS = {  # focal length, F-number, half field, d10, d17, d24, d26, d52
    1: (8.9, 1.8, 31.72, 2.71, 269.28, 0.22, 0.86, 10.702246),
    2: (85.0, 1.8, 3.7, 151.2, 96.9, 5.24, 19.73, 10.697107),
    3: (890.0, 4.6, 0.35, 198.1, 1.99, 27.64, 45.35, 10.700141),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-99019.6, 1.00187e-06, -7.44468e-10, 5.01326e-13),
    19: (-18.7503, 2.4555e-07, 7.82502e-11, -3.75504e-15),
    25: (13.6886, -1.59307e-07, -1.02866e-10, 3.28743e-15),
}  # fmt: skip


def rows(d10, d17, d24, d26, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (8000.0, 6.0, (1.834, 37.2)),  # 1
        (373.691, 1.54, None),
        (361.776, 26.52, (1.43387, 95.1)),
        (-518.88, 25.95, None),
        (370.52, 17.79, (1.43387, 95.1)),  # 5
        (-3369.467, 0.25, None),
        (241.028, 17.39, (1.43387, 95.1)),
        (861.689, 1.2, None),
        (203.79, 14.06, (1.497, 81.5)),
        (421.379, d10, None),  # 10
        (3657.872, 2.2, (2.0033, 28.3)),
        (40.621, 10.0, None),
        (-45.369, 1.4, (1.883, 40.8)),
        (98.142, 5.97, (1.95906, 17.5)),
        (-67.097, 0.69, None),  # 15
        (-64.854, 1.6, (1.755, 52.3)),
        (-212.532, d17, None),
        (140.986, 10.25, (1.56907, 71.3)),
        (-186.006, 0.5, None),
        (102.215, 13.53, (1.56907, 71.3)),  # 20
        (-162.778, 0.2, None),
        (159.988, 2.5, (1.84666, 23.8)),
        (60.722, 13.35, (1.43875, 94.9)),
        (-6797.0, d24, None),
        (254.766, 5.14, (1.60311, 60.6)),  # 25
        (-369.734, d26, None),
        (0.0, 2.93, None),  # 27: stop
        (-155.154, 1.4, (1.83481, 42.7)),
        (24.535, 6.89, (1.76182, 26.5)),
        (2780.241, 3.7, None),  # 30
        (-96.909, 1.85, (1.83481, 42.7)),
        (71.731, 0.15, None),
        (33.014, 4.69, (1.84666, 23.8)),
        (155.745, 5.42, None),
        (-122.347, 1.58, (1.83481, 42.7)),  # 35
        (58.258, 7.24, None),
        (-72.547, 1.91, (1.71736, 29.5)),
        (34.123, 15.0, (1.6516, 58.5)),
        (-50.824, 3.0, None),
        (-403.126, 4.32, (1.54814, 45.8)),  # 40
        (-47.125, 3.12, None),
        (-68.761, 3.07, (1.883, 40.8)),
        (37.681, 9.19, (1.51742, 52.4)),
        (-49.851, 0.2, None),
        (164.69, 7.05, (1.497, 81.5)),  # 45
        (-34.793, 2.5, (1.83481, 42.7)),
        (-98.072, 1.18, None),
        (69.22, 7.25, (1.54814, 45.8)),
        (-56.118, 14.45, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 50
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, d52, None),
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
