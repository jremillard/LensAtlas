"""US9979892B2/example-1: zoom lens, 25 elements, 10.21 to 117.88 mm, f/1.87 to 1.78. RayOptics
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
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d20, d29, d36, d41, d46
    1: (10.21, 1.87, 38.07, 1.3, 140.68, 45.0, 0.55, 3.37),
    2: (56.31, 1.79, 8.09, 97.55, 25.82, 51.27, 1.9, 14.33),
    3: (117.88, 1.78, 3.88, 121.61, 3.81, 59.53, 0.55, 5.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    31: (0.0, -9.57947e-07, -6.53262e-11, -2.0071e-13, 0.0),
    44: (0.0, 4.28288e-07, 2.77206e-10, -5.06765e-15, 1.71241e-16),
}  # fmt: skip


def rows(d20, d29, d36, d41, d46):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (196.578, 3.8, (1.7725, 49.6)),  # 1
        (94.834, 24.61, None),
        (438.686, 3.3, (1.713, 53.9)),
        (186.532, 24.38, None),
        (-232.9, 3.2, (1.6968, 55.5)),  # 5
        (387.879, 0.2, None),
        (218.577, 15.33, (1.84666, 23.8)),
        (-1457.607, 4.72, None),
        (-500.097, 8.63, (1.497, 81.5)),
        (-206.143, 0.15, None),  # 10
        (-1725.295, 22.35, (1.51633, 64.1)),
        (-109.692, 3.6, (1.69895, 30.1)),
        (-225.917, 20.26, None),
        (212.315, 3.8, (1.7495, 35.3)),
        (103.489, 21.72, (1.497, 81.5)),  # 15
        (-2744.339, 0.2, None),
        (180.844, 19.12, (1.43387, 95.1)),
        (-242.755, 0.2, None),
        (130.297, 8.56, (1.43387, 95.1)),
        (300.0, d20, None),  # 20
        (88.254, 1.8, (1.7725, 49.6)),
        (34.999, 9.76, None),
        (-57.822, 1.8, (1.5924, 68.3)),
        (81.946, 0.05, (1.61937, 19.2)),
        (50.827, 8.82, None),  # 25
        (-50.321, 2.95, (1.5924, 68.3)),
        (-281.311, 2.96, None),
        (241.016, 6.17, (1.76182, 26.6)),
        (-68.202, d29, None),
        (0.0, 2.75, None),  # 30: stop
        (191.537, 2.83, (1.497, 81.5)),
        (-1287.606, 0.25, None),
        (43.567, 3.6, (1.76182, 26.6)),
        (60.603, 0.65, None),
        (69.534, 2.0, (1.7725, 49.6)),  # 35
        (44.45, d36, None),
        (487.924, 6.05, (1.618, 63.3)),
        (-92.839, 0.2, None),
        (1125.343, 2.0, (1.7859, 44.2)),
        (48.424, 11.25, (1.497, 81.5)),  # 40
        (-114.983, d41, None),
        (449.99, 10.15, (1.497, 81.5)),
        (-42.235, 1.8, (1.7725, 49.6)),
        (-479.326, 0.2, None),
        (74.188, 12.4, (1.43387, 95.1)),  # 45
        (-54.538, d46, None),
        (0.0, 50.0, (1.6968, 55.5)),
        (0.0, 19.0, (1.51633, 64.2)),
        (0.0, 16.56, None),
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
