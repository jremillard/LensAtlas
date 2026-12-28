"""US12613398B2/example-4: zoom lens, 26 elements, 28 to 504 mm, f/2.8 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 32

POSITIONS = {  # focal length, F-number, half field, d15, d24, d27, d31
    1: (28.0, 2.8, 11.11, 1.37, 55.93, 18.15, 1.02),
    2: (119.0, 2.8, 2.65, 45.03, 7.96, 22.57, 0.91),
    3: (504.0, 5.0, 0.63, 62.79, 10.14, 0.96, 2.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    29: (0.0, 1.70742e-06, -1.9749e-10, -2.67824e-12, -5.56268e-16),
}  # fmt: skip


def rows(d15, d24, d27, d31):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (158.379, 7.68, (1.48749, 70.2)),  # 1
        (458.815, 0.2, None),
        (86.587, 16.71, (1.43387, 95.1)),
        (1355.412, 10.36, None),
        (91.18, 2.8, (1.6516, 58.5)),  # 5
        (55.979, 14.88, (1.43875, 94.7)),
        (295.47, 4.88, None),
        (-1256.109, 2.5, (1.755, 52.3)),
        (67.535, 15.01, None),
        (92.766, 7.82, (1.43387, 95.1)),  # 10
        (-1027.597, 0.2, None),
        (72.469, 7.08, (1.43387, 95.1)),
        (379.015, 2.61, None),
        (256.634, 2.5, (1.6516, 58.5)),
        (161.847, d15, None),  # 15
        (128.039, 0.9, (1.75106, 43.1)),
        (18.527, 4.24, None),
        (715.19, 6.11, (1.673, 38.3)),
        (-15.449, 0.8, (1.618, 63.3)),
        (32.797, 0.47, None),  # 20
        (21.236, 3.83, (1.6134, 44.3)),
        (11750.378, 1.47, None),
        (-36.384, 0.8, (1.53775, 74.7)),
        (78.28, d24, None),
        (-40.901, 0.8, (1.717, 47.9)),  # 25
        (37.675, 2.22, (1.84666, 23.8)),
        (157.725, d27, None),
        (47.475, 5.76, (1.59522, 67.7)),
        (-63.719, 0.1, None),
        (3661.19, 3.52, (1.43875, 94.7)),  # 30
        (-48.534, d31, None),
        (0.0, 0.5, None),  # 32: stop
        (68.799, 5.72, (1.43875, 94.7)),
        (-27.34, 0.9, (1.8061, 40.9)),
        (175.669, 34.75, None),  # 35
        (23.294, 4.96, (1.43875, 94.7)),
        (-112.299, 0.48, None),
        (317.277, 0.8, (1.6516, 58.5)),
        (13.854, 3.87, (1.60342, 38)),
        (32.788, 10.45, None),  # 40
        (79.696, 0.8, (1.95375, 32.3)),
        (122.63, 1.85, (1.56732, 42.8)),
        (-179.894, 0.21, None),
        (68.195, 3.68, (1.54072, 47.2)),
        (-21.636, 0.8, (1.8592, 33)),  # 45
        (-193.01, 5.0, None),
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
