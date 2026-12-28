"""US11921268B2/example-5: zoom lens, 22 elements, 45.23 to 137.91 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d14, d21, d23, d26, d39
    1: (45.23, 2.25, 25.57, 1.2, 31.99, 9.43, 19.42, 50.43),
    2: (73.42, 2.25, 16.42, 25.98, 6.62, 15.63, 12.31, 51.93),
    3: (137.91, 2.25, 8.92, 50.76, 6.21, 0.69, 1.38, 53.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (0.0, 1.01077e-06, -2.22549e-11, 7.93069e-15),
}  # fmt: skip


def rows(d14, d21, d23, d26, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (5000.0, 6.73, (1.51633, 64.1)),  # 1
        (-218.952, 0.2, None),
        (-468.83, 3.0, (1.64, 60.1)),
        (155.55, 28.09, None),
        (-137.297, 2.4, (1.64, 60.1)),  # 5
        (118.842, 4.35, (1.84666, 23.8)),
        (291.662, 3.53, None),
        (490.312, 8.33, (1.497, 81.5)),
        (-116.379, 0.3, None),
        (161.958, 2.5, (1.84666, 23.8)),  # 10
        (76.635, 13.18, (1.497, 81.5)),
        (-245.077, 0.3, None),
        (73.695, 9.68, (1.713, 53.9)),
        (365.649, d14, None),
        (322.974, 1.5, (1.53775, 74.7)),  # 15
        (40.58, 5.87, None),
        (-233.323, 1.5, (1.65412, 39.7)),
        (44.662, 4.66, (1.8081, 22.8)),
        (217.058, 4.42, None),
        (-51.734, 1.5, (1.72, 46)),  # 20
        (-172.075, d21, None),
        (-97.322, 1.5, (1.497, 81.5)),
        (0.0, d23, None),
        (0.0, 3.14, None),  # 24: stop
        (83.451, 5.77, (1.95375, 32.3)),  # 25
        (-376.283, d26, None),
        (60.853, 8.41, (1.43875, 94.7)),
        (-131.467, 0.29, None),
        (155.251, 1.5, (1.80518, 25.4)),
        (29.779, 9.9, (1.53775, 74.7)),  # 30
        (324.275, 10.58, None),
        (511.524, 6.4, (1.8061, 40.9)),
        (-41.253, 1.1, (1.95375, 32.3)),
        (-152.289, 3.78, None),
        (69.653, 13.97, (1.89286, 20.4)),  # 35
        (-32.235, 1.1, (1.85478, 24.8)),
        (36.547, 4.68, None),
        (71.131, 3.23, (1.53172, 48.8)),
        (997.399, d39, None),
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
