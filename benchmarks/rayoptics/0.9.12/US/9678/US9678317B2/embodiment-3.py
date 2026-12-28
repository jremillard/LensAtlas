"""US9678317B2/embodiment-3: zoom lens, 23 elements, 45 to 450 mm, f/4 to 5.44. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d9, d18, d21, d40
    1: (45.0, 4.0, 19.01, 2.58, 105.87, 1.62, 50.53756),
    2: (225.0, 4.0, 3.94, 84.86, 9.62, 15.59, 50.577658),
    3: (450.0, 5.44, 1.97, 102.53, 5.63, 1.9, 50.594044),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (26.6952, 1.14636e-08, -6.88265e-10, 5.30064e-13, -2.68365e-15, 3.77686e-18),
    23: (-1.35273, 4.87432e-07, 6.8922e-11, 8.71132e-13, -1.68652e-15, 1.79632e-18),
}  # fmt: skip


def rows(d9, d18, d21, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (157.51, 3.24, (1.7725, 49.6)),  # 1
        (95.072, 19.46, (1.43387, 95.1)),
        (-191.109, 1.0, None),
        (-166.514, 2.59, (1.7725, 49.6)),
        (-710.449, 18.15, None),  # 5
        (176.125, 10.1, (1.497, 81.5)),
        (-264.901, 0.12, None),
        (131.655, 5.69, (1.43387, 95.1)),
        (231.485, d9, None),
        (187.641, 1.2, (1.755, 52.3)),  # 10
        (29.33, 7.31, None),
        (-89.656, 1.2, (1.59522, 67.7)),
        (42.559, 6.16, (1.72047, 34.7)),
        (-149.5, 2.87, None),
        (-43.838, 1.2, (1.59522, 67.7)),  # 15
        (112.394, 0.2, None),
        (71.657, 4.37, (1.6134, 44.3)),
        (-190.404, d18, None),
        (-74.782, 1.2, (1.816, 46.6)),
        (143.656, 3.5, (1.84666, 23.8)),  # 20
        (-433.333, d21, None),
        (159.347, 5.57, (1.72916, 54.7)),
        (-80.436, 0.15, None),
        (38.413, 9.36, (1.497, 81.5)),
        (-136.507, 1.2, (2.0033, 28.3)),  # 25
        (160.444, 0.2, None),
        (39.891, 7.6, (1.618, 63.3)),
        (-325.501, 12.6, None),
        (0.0, 1.97, None),  # 29: stop
        (-385.088, 0.9, (1.883, 40.8)),  # 30
        (19.984, 8.25, (1.43875, 94.9)),
        (-29.856, 1.5, None),
        (-25.114, 4.24, (1.65412, 39.7)),
        (-14.89, 0.9, (1.7725, 49.6)),
        (-98.116, 2.38, None),  # 35
        (-66.091, 0.8, (1.816, 46.6)),
        (61.343, 4.37, (1.72047, 34.7)),
        (-34.826, 30.44, None),
        (-249.121, 2.56, (1.6134, 44.3)),
        (-96.914, d40, None),  # 40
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
