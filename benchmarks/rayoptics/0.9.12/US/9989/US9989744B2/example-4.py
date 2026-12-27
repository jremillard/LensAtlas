"""US9989744B2/example-4: zoom lens, 19 elements, 10.3 to 97 mm, f/4.09 to 5.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d17, d23, d33
    1: (10.3, 4.09, 40.21337, 2.1, 17.38897, 4.87082, 2.59389, 5.29632, 13.94946),
    2: (50.00013, 5.78, None, 28.5, 3.31447, 3.98262, 3.48209, 3.42829, 33.44353),
    3: (97.00039, 5.81, None, 39.66696, 2.0, 1.6, 5.86471, 3.3, 33.067976),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-9.7294, 4.64796e-05, -4.09659e-07, 2.44519e-09, -9.90503e-12),
    21: (-2.576, 1.7259e-05, 9.45415e-08, -1.00397e-09, 0.0),
    33: (-20.8082, -1.67719e-05, -2.11776e-07, -4.15932e-10, -1.15008e-11),
}  # fmt: skip


def rows(d5, d13, d14, d17, d23, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (104.5118, 1.6, (2.0033, 28.27)),  # 1
        (39.3751, 7.4, (1.49782, 82.57)),
        (-463.5701, 0.1, None),
        (40.3116, 5.4, (1.83481, 42.73)),
        (241.9089, d5, None),  # 5
        (79.9711, 1.0, (1.85135, 40.1)),
        (8.1252, 4.85, None),
        (-14.2116, 1.0, (1.883, 40.66)),
        (124.9279, 0.1, None),
        (30.8124, 3.35, (1.80809, 22.74)),  # 10
        (-15.1873, 0.3, None),
        (-13.2222, 1.0, (1.883, 40.66)),
        (-23.0302, d13, None),
        (0.0, d14, None),  # 14: stop
        (26.1923, 1.0, (1.954, 33.46)),  # 15
        (12.2483, 2.85, (1.71999, 50.27)),
        (-43.5073, d17, None),
        (14.5527, 2.85, (1.49782, 82.57)),
        (-40.3302, 1.0, (1.95, 29.37)),
        (173.4596, 2.15, None),  # 20
        (-105.0156, 1.0, (1.8061, 40.71)),
        (10.9037, 2.2, (1.80809, 22.74)),
        (28.6084, d23, None),
        (30.6882, 2.85, (1.57957, 53.74)),
        (-18.3905, 0.1, None),  # 25
        (18.8919, 3.6, (1.51823, 58.82)),
        (-13.1344, 1.0, (2.00069, 25.46)),
        (-2198.5412, 0.75, None),
        (412.2295, 1.0, (1.954, 33.46)),
        (12.8823, 3.5, (1.7552, 27.57)),  # 30
        (-23.7185, 1.15, None),
        (-16.1296, 1.0, (1.8061, 40.71)),
        (-97.3104, d33, None),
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
