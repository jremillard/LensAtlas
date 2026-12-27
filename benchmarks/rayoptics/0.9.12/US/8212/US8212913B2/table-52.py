"""US8212913B2/table-52: zoom lens, 12 elements, 4.752 to 83.973 mm, f/2.92 to 4.37. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.7524, 2.91562, 38.5454, 0.6, 29.6525, 6.2287, 5.5385, 0.871963),
    2: (33.0032, 3.50436, None, 26.3784, 3.5682, 7.7696, 11.4942, 0.849158),
    3: (83.9726, 4.37235, None, 33.7301, 1.2833, 18.7938, 3.3117, 0.867437),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.62421e-04, -5.46018e-06, -2.08666e-08, 3.38209e-10),
    9: (0.0, 3.04145e-04, -5.70366e-06, -4.84756e-08, 8.9491e-10),
    16: (0.0, -4.47482e-04, 1.76247e-06, -1.13759e-06, 3.42796e-08),
    19: (0.0, -1.10092e-05, 1.76768e-06, -2.44426e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.86281, 1.15, (1.84666, 23.8)),  # 1
        (33.24858, 5.1648, (1.497, 81.6)),
        (-658.43417, 0.15, None),
        (31.59626, 3.245, (1.62299, 58.1)),
        (73.16804, d5, None),  # 5
        (62.19494, 0.7, (1.90366, 31.3)),
        (7.68819, 4.3028, None),
        (-25.45386, 0.8, (1.66547, 55.2)),
        (27.04745, 0.9837, None),
        (17.54224, 2.1196, (1.92286, 20.9)),  # 10
        (-63.29959, 0.55, (1.83481, 42.7)),
        (63.67954, d12, None),
        (0.0, 1.2, None),  # 13: stop
        (8.17821, 1.5446, (1.6968, 55.5)),
        (50.15175, 2.8527, None),  # 15
        (10.58685, 1.5808, (1.66547, 55.2)),
        (-17.29764, 0.4492, (1.71736, 29.5)),
        (6.92061, d18, None),
        (14.4209, 2.8874, (1.60602, 57.4)),
        (-11.35612, 0.5498, (1.68893, 31.2)),  # 20
        (-38.87902, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
