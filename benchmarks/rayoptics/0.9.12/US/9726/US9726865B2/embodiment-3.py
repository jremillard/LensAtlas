"""US9726865B2/embodiment-3: zoom lens, 16 elements, 28.78 to 102.35 mm, f/3.6 to 5.7. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d23, d28
    1: (28.78, 3.6, 38.0, 3.0, 20.226, 1.5, 12.694, 44.000002),
    2: (55.0, 4.6, 20.9, 16.932, 7.624, 9.46, 6.174, 58.472088),
    3: (102.35, 5.7, 11.5, 40.962, 1.7, 14.621, 1.964, 75.116705),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 6.368e-06, 2.884e-09, -1.494e-11, 1.467e-13),
    24: (0.0, -4.098e-06, -1.38e-08, 7.233e-10, -5.479e-13),
    25: (0.0, 9.75e-06, 6.033e-09, 2.891e-10, 1.235e-12),
}  # fmt: skip


def rows(d5, d14, d20, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (214.489, 1.5, (1.84666, 23.8)),  # 1
        (109.074, 5.01, (1.59522, 67.7)),
        (-742.721, 0.1, None),
        (46.196, 4.39, (1.58267, 46.4)),
        (68.86, d5, None),  # 5
        (66.225, 0.25, (1.52972, 42.7)),
        (66.224, 1.1, (1.91082, 35.2)),
        (16.397, 7.02, None),
        (-61.511, 0.82, (1.741, 52.7)),
        (45.418, 0.59, None),  # 10
        (30.795, 4.34, (1.80518, 25.4)),
        (-33.985, 0.51, None),
        (-25.592, 0.8, (1.883, 40.8)),
        (-240.507, d14, None),
        (0.0, 2.92, None),  # 15: stop
        (76.632, 5.17, (1.6516, 58.5)),
        (-47.417, 0.1, None),
        (25.212, 1.0, (1.80518, 25.4)),
        (15.5, 5.89, (1.497, 81.6)),
        (-109.942, d20, None),  # 20
        (-49.359, 0.8, (1.72342, 38)),
        (20.047, 2.64, (1.84666, 23.8)),
        (106.89, d23, None),
        (199.948, 5.76, (1.61881, 63.8)),
        (-29.536, 0.1, None),  # 25
        (-339.11, 1.0, (1.66998, 39.3)),
        (17.914, 6.61, (1.53775, 74.7)),
        (135.508, d28, None),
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
