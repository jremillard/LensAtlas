"""US12461350B2/example-7: zoom lens, 17 elements, 24.719 to 116.376 mm, f/4.02 to 3.93. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d26, d31
    1: (24.719, 4.021, 43.2175, 1.5, 24.282, 2.794, 13.774, 31.982154),
    2: (49.998, 4.002, None, 18.887, 10.191, 9.964, 6.61, 42.521515),
    3: (116.376, 3.926, None, 47.293, 1.5, 14.559, 2.0, 53.982648),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.24e-06, -1.15e-08, 3.02e-11, -8.79e-14),
    13: (0.0, -1.43e-05, -1.33e-08, -5.1e-11, 0.0),
    27: (0.0, -1.47e-05, 1.13e-08, -2.76e-11, 4.12e-14),
}  # fmt: skip


def rows(d5, d13, d21, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (283.5229, 1.2, (1.92977, 22.73)),  # 1
        (119.3566, 7.614, (1.62731, 59.3)),
        (-306.6234, 0.1, None),
        (58.2419, 5.694, (1.68348, 54.8)),
        (112.1247, d5, None),  # 5
        (61.1639, 1.05, (1.95375, 32.33)),
        (16.7682, 6.528, None),
        (-48.0056, 1.2, (1.63405, 48.62)),
        (36.1607, 0.072, None),
        (37.5381, 6.174, (1.83903, 22.53)),  # 10
        (-39.8053, 0.669, None),
        (-28.1171, 1.2, (1.63986, 47.96)),
        (-1914.8873, d13, None),
        (41.4516, 3.732, (1.61902, 50.46)),
        (-97.1656, 0.1, None),  # 15
        (0.0, 0.1, None),  # 16: stop
        (38.226, 1.2, (1.93576, 24.59)),
        (18.3463, 5.602, (1.49832, 82.3)),
        (-204.0101, 0.1, None),
        (49.2905, 3.065, (1.60827, 51.93)),  # 20
        (-274.5974, d21, None),
        (-35.1525, 3.773, (1.92286, 20.88)),
        (-18.1573, 1.2, (1.68125, 44.03)),
        (-141.1201, 2.206, None),
        (-61.1886, 1.2, (1.69645, 42.85)),  # 25
        (410.7714, d26, None),
        (119.4429, 5.772, (1.49782, 82.57)),
        (-24.7394, 0.1, None),
        (77.722, 7.049, (1.69374, 43.05)),
        (-23.5357, 6.167, (1.89452, 29.31)),  # 30
        (91.795, d31, None),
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
