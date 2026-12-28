"""US11640048B2/example-7: zoom lens, 12 elements, 103.01 to 388.49 mm, f/5.66 to 8.24. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d7, d14, d18, d22, d24
    1: (103.01, 5.66, 11.86, 3.83, 43.74, 13.89, 19.04, 8.35, 38.75),
    2: (200.0, 6.74, 6.17, 54.48, 29.71, 8.93, 11.26, 16.13, 57.75),
    3: (388.49, 8.24, 3.19, 85.07, 1.96, 6.36, 2.0, 25.39, 88.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    23: (0.0, -2.02738e-05, 1.15136e-07, -1.58449e-10),
    24: (0.0, -1.75544e-05, 1.08061e-07, -1.59945e-10),
}  # fmt: skip


def rows(d3, d7, d14, d18, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (90.278, 2.21, (1.834, 37.2)),  # 1
        (60.254, 7.53, (1.497, 81.5)),
        (-315.072, d3, None),
        (-100.246, 1.2, (1.72916, 54.7)),
        (30.087, 0.09, None),  # 5
        (30.234, 2.96, (1.90366, 31.3)),
        (70.606, d7, None),
        (34.152, 5.57, (1.48749, 70.2)),
        (-55.107, 0.19, None),
        (42.435, 2.98, (1.56883, 56.4)),  # 10
        (648.789, 1.29, None),
        (-60.449, 1.5, (1.834, 37.2)),
        (86.353, 3.89, None),
        (0.0, d14, None),  # 14: stop
        (43.048, 1.46, (2.001, 29.1)),  # 15
        (26.165, 5.88, None),
        (40.924, 3.55, (1.57099, 50.8)),
        (-59.762, d18, None),
        (-155.948, 2.07, (1.84666, 23.8)),
        (-46.076, 1.06, None),  # 20
        (-47.036, 1.2, (1.72916, 54.7)),
        (49.263, d22, None),
        (-53.987, 1.42, (1.5311, 55.9)),
        (-88.772, d24, None),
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
