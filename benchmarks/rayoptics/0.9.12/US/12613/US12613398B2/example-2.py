"""US12613398B2/example-2: zoom lens, 26 elements, 28 to 504 mm, f/2.8 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d16, d25, d28
    1: (28.0, 2.8, 11.11, 0.95, 53.65, 15.86),
    2: (119.0, 2.8, 2.65, 41.44, 8.38, 20.63),
    3: (504.0, 5.0, 0.63, 57.98, 10.62, 1.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    31: (0.0, 1.61302e-06, -4.17392e-10, -2.87905e-12, 2.15425e-15),
}  # fmt: skip


def rows(d16, d25, d28):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (215.27, 10.24, (1.48749, 70.2)),  # 1
        (-612.508, 0.2, None),
        (80.32, 16.8, (1.43387, 95.1)),
        (917.486, 0.89, None),
        (82.082, 15.48, (1.43875, 94.7)),  # 5
        (-565.724, 2.5, (1.6516, 58.5)),
        (54.4, 18.95, None),
        (-136.841, 2.5, (1.755, 52.3)),
        (-5583.956, 8.96, None),
        (144.813, 8.75, (1.43387, 95.1)),  # 10
        (-170.976, 0.2, None),
        (72.597, 8.62, (1.43387, 95.1)),
        (7517.849, 1.35, None),
        (170.015, 4.08, (1.75106, 43.1)),
        (90002.432, 2.0, (1.83481, 42.7)),  # 15
        (138.605, d16, None),
        (70.958, 0.9, (1.75106, 43.1)),
        (15.893, 4.69, None),
        (-46.04, 4.72, (1.673, 38.3)),
        (-12.867, 0.8, (1.618, 63.3)),  # 20
        (43.887, 0.49, None),
        (24.958, 3.76, (1.6134, 44.3)),
        (-50.522, 0.87, None),
        (-26.58, 0.8, (1.53775, 74.7)),
        (134.689, d25, None),  # 25
        (-36.17, 0.8, (1.717, 47.9)),
        (38.32, 2.45, (1.84666, 23.8)),
        (239.276, d28, None),
        (0.0, 0.5, None),  # 29: stop
        (52.648, 6.24, (1.59522, 67.7)),  # 30
        (-57.9, 0.1, None),
        (121.876, 4.43, (1.43875, 94.7)),
        (-54.248, 0.1, None),
        (210.887, 5.51, (1.43875, 94.7)),
        (-28.51, 0.9, (1.8061, 40.9)),  # 35
        (408.945, 34.56, None),
        (18.28, 7.41, (1.43875, 94.7)),
        (-155.178, 2.99, None),
        (-395.036, 0.8, (1.6516, 58.5)),
        (11.748, 6.93, (1.60342, 38)),  # 40
        (-39.304, 1.35, None),
        (-25.242, 0.8, (1.95375, 32.3)),
        (17.012, 3.76, (1.56732, 42.8)),
        (-58.292, 1.58, None),
        (40.527, 2.28, (1.64769, 33.8)),  # 45
        (-256.35, 5.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 7.4, None),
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
