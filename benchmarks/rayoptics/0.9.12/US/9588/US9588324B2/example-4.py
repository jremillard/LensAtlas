"""US9588324B2/example-4: zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d18, d24
    1: (12.4, 1.8, 45.89, 0.5, 3.5, 8.78, 3.16, 0.5),
    2: (21.04, 2.2, None, 9.37, 4.04, 4.08, 2.09, 6.46),
    3: (35.71, 2.42, None, 13.48, 3.5, 0.85, 0.5, 17.45),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 2.65935e-06, 2.58636e-08, -1.43797e-10),
    5: (0.0, -7.67951e-06, 6.98003e-08, 0.0),
    9: (0.0, 1.61068e-05, 3.21198e-09, 0.0),
    12: (0.0, -3.61258e-05, 9.64754e-08, -3.6071e-10),
    13: (0.0, 5.10546e-05, -4.63312e-08, 0.0),
    17: (0.0, -5.187e-07, 3.60189e-08, 9.28612e-11),
    18: (0.0, 8.85449e-05, 1.14899e-07, 2.05052e-10),
    21: (0.0, 7.76872e-05, 3.15103e-07, 0.0),
    24: (0.0, 3.1775e-06, 1.87972e-07, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d18, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.021, 1.2, (1.92286, 20.88)),  # 1
        (28.24, 6.82, (1.72916, 54.68)),
        (420.457, d3, None),
        (105.858, 0.7, (1.85135, 40.1)),
        (12.174, 5.17, None),  # 5
        (-229.834, 0.7, (1.85135, 40.1)),
        (19.226, 3.21, (1.94595, 17.98)),
        (-110.413, d8, None),
        (-16.0, 0.7, (1.85135, 40.1)),
        (-32.294, d10, None),  # 10
        (0.0, 1.2, None),  # 11: stop
        (18.179, 6.7, (1.7432, 49.34)),
        (-28.413, 3.2, None),
        (57.975, 0.7, (1.92286, 20.88)),
        (11.506, 3.9, (1.58313, 59.38)),  # 15
        (22.947, 0.68, None),
        (19.599, 7.0, (1.53071, 55.69)),
        (-16.419, d18, None),
        (-54.476, 2.24, (1.92286, 20.88)),
        (-27.007, 0.5, None),  # 20
        (-54.849, 2.0, (1.53071, 55.69)),
        (106.919, 4.81, None),
        (-12.578, 0.8, (1.85135, 40.1)),
        (-31.258, d24, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 25
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
