"""US8411367B2/example-7: zoom lens, 17 elements, 4.76 to 92.8 mm, f/2.87 to 4.83. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d27
    1: (4.76, 2.87, 38.455, 1.0, 26.32, 1.03, 6.41),
    2: (20.52, 4.74, None, 16.08, 8.64, 15.79, 12.96),
    3: (92.8, 4.83, None, 37.21, 2.3, 16.06, 13.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 5.27314e-05, -3.41835e-07, 1.42488e-09, -2.27996e-12, 0.0),
    14: (0.0, -9.39251e-05, -3.55374e-07, 3.55597e-09, -5.33578e-10, 0.0),
    16: (0.0, -8.77784e-05, -1.01116e-06, 5.6418e-08, -2.23368e-09, 3.59187e-11),
    22: (0.0, -2.17277e-04, 5.36299e-06, -5.28517e-07, 1.1033e-08, -1.3725e-10),
    23: (0.0, -1.09771e-04, 5.91402e-06, -5.0913e-07, 8.38419e-09, -4.36735e-11),
    28: (0.0, 8.15873e-04, 4.82675e-06, -2.20386e-06, 4.1051e-08, 0.0),
    29: (0.0, 1.26016e-03, 1.60282e-05, -3.90922e-06, 7.56282e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d27):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.493, 2.67, (1.63336, 23.36)),  # 1
        (7553.573, 0.89, (1.63493, 23.9)),
        (32.095, 4.7, (1.48749, 70.23)),
        (88340.187, 0.1, None),
        (36.513, 2.71, (1.72916, 54.68)),  # 5
        (98.569, d6, None),
        (56.969, 1.1, (1.883, 40.76)),
        (7.154, 4.79, None),
        (-46.254, 0.8, (1.883, 40.76)),
        (12.396, 0.01, (1.514, 42.83)),  # 10
        (12.396, 4.87, (1.78472, 25.68)),
        (-13.411, 1.15, None),
        (-13.602, 0.8, (1.7725, 49.6)),
        (-679.809, d14, None),
        (0.0, 1.3, None),  # 15: stop
        (10.743, 4.93, (1.58913, 61.14)),
        (-78.051, 0.1, None),
        (28.041, 2.77, (1.84666, 23.78)),
        (10.632, 1.42, None),
        (14.23, 3.12, (1.497, 81.54)),  # 20
        (-36.985, 0.64, None),
        (108.705, 1.36, (1.53071, 55.69)),
        (34.607, d23, None),
        (19.13, 2.68, (1.497, 81.54)),
        (-119.09, 0.01, (1.514, 42.83)),  # 25
        (-119.09, 0.82, (1.804, 46.57)),
        (76.031, d27, None),
        (147.374, 1.63, (1.53071, 55.69)),
        (-67.939, 1.09, None),
        (0.0, 4.0, (1.5168, 64.2)),  # 30
        (0.0, 0.97, None),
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
