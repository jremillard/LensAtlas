"""US11899190B2/example-3: zoom lens, 11 elements, 18.725 to 52.826 mm, f/3.59 to 5.95. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d17, d19
    1: (18.7252, 3.59121, 49.5276, 0.5, 21.3171, 6.1698, 5.5),
    2: (31.4517, 4.59215, None, 8.6531, 8.3279, 8.8509, 14.7009),
    3: (52.8261, 5.94699, None, 30.9673, 2.4958, 8.5415, 31.3777),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (0.0, 3.18014e-06, -7.23233e-08, -5.81701e-10, 1.23499e-12, -1.4072e-13, 0.0),
    12: (0.0, 3.46601e-05, -3.47479e-08, -3.40482e-10, -1.62899e-11, 0.0, 0.0),
    18: (0.0, 8.82062e-05, 8.52602e-09, -7.77333e-09, 4.03562e-11, 2.41659e-12, -2.15259e-14),
    19: (0.0, 1.0227e-04, -4.92649e-07, 3.36192e-09, -1.03646e-10, 2.27915e-12, -1.34418e-14),
}  # fmt: skip


def rows(d2, d9, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (103.7644, 4.4744, (1.59283, 68.6)),  # 1
        (1198.1905, d2, None),
        (62.4265, 1.1, (2.001, 29.1)),
        (14.3267, 8.6107, None),
        (-54.9883, 3.5613, (1.59283, 68.6)),  # 5
        (17.8691, 8.6924, (1.85883, 30)),
        (-178.4818, 0.1524, None),
        (-177.0796, 0.8, (1.834, 37.3)),
        (696.315, d9, None),
        (0.0, 1.4, None),  # 10: stop
        (19.9633, 3.456, (1.80998, 40.9)),
        (56.3623, 3.1835, None),
        (29.5818, 3.653, (1.497, 81.6)),
        (-29.5818, 2.0803, None),
        (0.0, 0.6, (1.8061, 33.3)),  # 15
        (10.0729, 4.7474, (1.497, 81.6)),
        (-38.6209, d17, None),
        (-38.7438, 1.5, (1.58313, 59.5)),
        (189.2584, d19, None),
        (-38.9401, 2.7514, (2.00272, 19.3)),  # 20
        (-30.2676, 20.0003, None),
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
