"""US8004585B2/embodiment-3: zoom lens, 14 elements, 14.405 to 43.972 mm, f/3.61 to 5.44. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d25
    1: (14.4045, 3.60886, 40.5307, 0.5, 2.4989, 10.1759, 15.176671),
    2: (25.1613, 4.78574, None, 3.4867, 2.3529, 4.2462, 26.868589),
    3: (43.9722, 5.43549, None, 15.3708, 3.0325, 1.6, 33.356076),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -9.31373e-05, -8.61821e-07, 1.81544e-08, -1.10493e-09),
}  # fmt: skip


def rows(d4, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.7506, 1.2, (1.84666, 23.8)),  # 1
        (20.7789, 0.01, (1.56732, 42.8)),
        (20.7789, 6.159, (1.8042, 46.5)),
        (120.4146, d4, None),
        (37.6008, 0.7, (1.883, 40.8)),  # 5
        (8.726, 4.7088, None),
        (-55.8248, 0.7, (1.8042, 46.5)),
        (20.7217, 0.15, None),
        (14.4154, 3.2277, (1.84666, 23.8)),
        (-49.2105, d10, None),  # 10
        (-17.4717, 0.8, (1.8042, 46.5)),
        (-253.9015, d12, None),
        (-169.6666, 1.5282, (1.72916, 54.7)),
        (-27.8326, 3.0, None),
        (0.0, 0.8, None),  # 15: stop
        (11.1103, 3.2056, (1.61016, 60.9)),
        (-17.8446, 0.01, (1.56732, 42.8)),
        (-17.8446, 0.9161, (1.83802, 26.3)),
        (-678.7226, 8.2164, None),
        (29.0957, 2.2645, (1.48749, 70.4)),  # 20
        (-15.6246, 0.8528, None),
        (-9.2556, 0.8, (1.80477, 45.9)),
        (93.9259, 1.8292, None),
        (30.397, 3.2749, (1.58369, 40)),
        (-26.565, d25, None),  # 25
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
