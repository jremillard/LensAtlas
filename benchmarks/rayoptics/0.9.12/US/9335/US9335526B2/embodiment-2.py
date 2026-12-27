"""US9335526B2/embodiment-2: zoom lens, 16 elements, 12.421 to 115.791 mm, f/4.15 to 5.8. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d21, d24, d27
    1: (12.421, 4.15081, 42.4899, 0.7, 30.3665, 14.4786, 1.6, 5.7284, 17.935266),
    2: (37.9234, 5.00058, None, 15.4112, 15.6572, 3.1429, 4.0645, 14.5977, 17.970427),
    3: (115.7911, 5.80043, None, 30.073, 1.0, 1.5024, 5.5232, 14.7749, 17.978933),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.87195e-05, -2.57784e-07, 1.12371e-09, -2.25069e-12),
    16: (0.0, -6.09744e-05, -6.48449e-07, -8.54942e-09, 4.94395e-11),
    19: (0.0, -7.56525e-05, 3.04293e-08, 1.1271e-08, -1.71193e-10),
    24: (0.0, -1.92125e-05, -5.49351e-07, 1.14022e-08, -2.22955e-10),
    25: (0.0, 1.88062e-05, 9.2772e-08, -6.08728e-10, 3.34374e-12),
}  # fmt: skip


def rows(d5, d12, d13, d21, d24, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (99.5616, 1.5, (1.84666, 23.8)),  # 1
        (46.8269, 6.9328, (1.497, 81.6)),
        (-199.9772, 0.2, None),
        (37.6963, 3.6714, (1.8042, 46.5)),
        (109.9273, d5, None),  # 5
        (-283.4955, 0.1, (1.51358, 51.6)),
        (513.4297, 1.0, (1.91082, 35.2)),
        (12.5736, 7.0302, None),
        (-17.5899, 0.6, (1.883, 40.8)),
        (-149.0194, 0.2, None),  # 10
        (105.1242, 2.7542, (1.95906, 17.5)),
        (-35.9188, d12, None),
        (0.0, d13, None),  # 13: stop
        (12.5045, 4.0925, (1.54814, 45.8)),
        (-60.0677, 0.2, None),  # 15
        (17.4121, 2.1017, (1.58313, 59.5)),
        (-47.0642, 0.55, (1.91082, 35.2)),
        (13.5329, 1.3, None),
        (19.2283, 4.9164, (1.58913, 61.3)),
        (-10.7389, 0.5, (1.84666, 23.8)),  # 20
        (-16.4545, d21, None),
        (-119.2821, 2.522, (1.92286, 20.9)),
        (-12.9329, 0.8, (1.88202, 37.2)),
        (12.0363, d24, None),
        (42.9231, 7.4238, (1.58913, 61.3)),  # 25
        (-14.2434, 0.7, (1.90366, 31.3)),
        (-28.7456, d27, None),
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
