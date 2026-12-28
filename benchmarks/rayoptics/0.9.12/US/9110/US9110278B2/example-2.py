"""US9110278B2/example-2: zoom lens, 16 elements, 11.3 to 23.3 mm, f/4.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d12, d31
    1: (11.3, 4.1, 62.42, 35.63, 38.811925),
    2: (18.0, 4.1, 50.24, 11.32, 52.878268),
    3: (23.3, 4.1, 42.88, 2.0, 64.002997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 8.21883e-06, -7.76339e-09, 7.51576e-12, -3.97942e-15, 8.79062e-19, 0.0),
    2: (0.0, 4.60093e-06, -2.60654e-09, 9.70241e-12, -3.87006e-15, -3.89386e-18, 0.0),
    4: (-0.813124, 1.2902e-05, -6.01423e-08, 5.35167e-11, -6.62488e-14, 6.40965e-17, 0.0),
    6: (-3.68713, 1.69004e-05, 1.26942e-08, 2.24261e-10, -1.06228e-12, 2.2838e-15, -7.14368e-20),
    31: (1.32754, 1.91236e-05, -2.19431e-09, 2.90687e-10, -1.44843e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (116.802, 3.5, (1.7725, 49.6)),  # 1
        (36.803, 11.86, None),
        (49.848, 3.5, (1.4971, 81.6)),
        (19.671, 10.84, None),
        (139.022, 2.8, (1.854, 40.4)),  # 5
        (39.65, 8.12, None),
        (-80.871, 2.0, (1.59522, 67.7)),
        (38.455, 4.01, None),
        (-266.681, 1.7, (1.59522, 67.7)),
        (50.285, 1.73, None),  # 10
        (45.349, 6.4, (1.883, 40.8)),
        (-91.148, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (23.627, 1.0, (1.91082, 35.3)),
        (13.527, 5.84, (1.6398, 34.5)),  # 15
        (309.605, 4.1, None),
        (70.421, 4.54, (1.54814, 45.8)),
        (-24.805, 0.23, None),
        (-26.417, 0.9, (1.91082, 35.3)),
        (74.786, 0.15, None),  # 20
        (26.165, 4.13, (1.59551, 39.2)),
        (-157.269, 1.5, None),
        (0.0, 0.0, None),
        (66.212, 0.9, (1.83481, 42.7)),
        (13.147, 4.71, (1.497, 81.5)),  # 25
        (59.817, 0.15, None),
        (21.451, 6.01, (1.497, 81.5)),
        (-21.035, 0.15, None),
        (-37.854, 0.9, (1.7725, 49.6)),
        (14.807, 6.31, (1.58313, 59.4)),  # 30
        (-52.985, d31, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
