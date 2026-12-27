"""US8908273B2/example-1: zoom lens, 18 elements, 16.48 to 33.95 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d9, d14, d22, d31
    1: (16.48, 2.884, 54.0, 27.04, 3.17, 12.5, 38.476183),
    2: (24.0, 2.884, None, 11.16, 7.34, 5.84, 48.492294),
    3: (33.95, 2.884, None, 1.8, 10.71, 0.23, 63.23835),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.191e-06, 3.912e-09, -2.338e-12, -3.89e-15, 4.026e-18),
    2: (-0.797, 6.823e-06, -5.387e-09, 1.031e-10, 0.0, 0.0),
    7: (-28.993, 1.022e-05, -3.084e-08, 3.47e-11, 0.0, 0.0),
    18: (3.319, -3.261e-06, 8.254e-10, -5.135e-11, 1.568e-13, 0.0),
    31: (6.218, 1.031e-05, 8.099e-09, -7.692e-12, 1.022e-13, 4.038e-18),
}  # fmt: skip


def rows(d9, d14, d22, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.7, 3.0, (1.7669, 46.85)),  # 1
        (14.895, 12.67, None),
        (-116.242, 1.55, (1.883, 40.76)),
        (156.108, 2.36, None),
        (-98.828, 1.5, (1.60172, 53.82)),  # 5
        (74.978, 0.2, (1.55389, 38.09)),
        (69.232, 1.0, None),
        (61.822, 5.25, (1.70021, 28.28)),
        (-86.463, d9, None),
        (52.267, 1.05, (1.84666, 23.78)),  # 10
        (25.362, 5.29, (1.61469, 43.67)),
        (-106.021, 5.34, None),
        (45.989, 4.66, (1.54698, 54.26)),
        (-95.889, d14, None),
        (0.0, 1.54, None),  # 15: stop
        (-134.732, 2.16, (1.83241, 24.09)),
        (-42.936, 1.0, (1.87807, 37.28)),
        (46.466, 4.55, None),
        (-27.688, 0.8, (1.883, 40.76)),
        (-86.93, 0.15, None),  # 20
        (138.182, 4.21, (1.84666, 23.78)),
        (-48.202, d22, None),
        (33.276, 8.09, (1.49782, 82.51)),
        (-34.972, 1.1, (1.85364, 41.5)),
        (1185.909, 0.05, None),  # 25
        (52.64, 5.97, (1.49782, 82.51)),
        (-53.87, 0.15, None),
        (47.612, 1.1, (1.883, 40.76)),
        (20.728, 11.77, (1.49782, 82.51)),
        (-42.553, 1.6, (1.883, 40.76)),  # 30
        (-100.578, d31, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
