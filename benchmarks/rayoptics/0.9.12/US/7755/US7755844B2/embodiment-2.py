"""US7755844B2/embodiment-2: zoom lens, 16 elements, 10.51 to 107.09 mm, f/2.79 to 6.17. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d26, d36
    1: (10.51, 2.79, 40.36, 1.3, 18.3438, 5.2128, 2.5, 0.49487),
    2: (26.5431, 4.09, 17.285, 11.32, 8.633, 3.0386, 18.5112, 0.48675),
    3: (70.0, 5.55, 6.74, 25.8332, 3.5633, 1.7943, 35.4533, 0.473348),
    4: (107.09, 6.17, 4.435, 30.8819, 1.3, 1.2, 42.4334, 0.466062),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.3827, -5.1076e-05, -6.3562e-07, 3.5189e-09, -9.1566e-11),
    21: (-1.6295, -1.4203e-04, -1.3887e-06, 1.7135e-08, -2.5332e-10),
    23: (2.3515, 1.8431e-04, 1.1194e-06, -1.5285e-08, 2.2509e-10),
}  # fmt: skip


def rows(d5, d13, d21, d26, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.7242, 1.2, (1.84666, 23.78)),  # 1
        (36.2962, 4.67, (1.497, 81.54)),
        (-2971.4409, 0.5, None),
        (50.4834, 3.0, (1.6485, 53.03)),
        (250.498, d5, None),  # 5
        (400.0, 1.0, (1.80139, 45.45)),
        (11.9419, 3.38, None),
        (-37.4745, 0.85, (1.7725, 49.6)),
        (20.4342, 0.1, None),
        (20.1829, 3.15, (1.8081, 22.76)),  # 10
        (-31.9455, 0.45, None),
        (-23.3756, 0.85, (1.755, 52.32)),
        (675.942, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (17.4036, 2.4, (1.618, 63.33)),  # 15
        (-32.9664, 0.1, None),
        (28.6888, 2.43, (1.497, 81.54)),
        (-16.3782, 0.8, (1.883, 40.76)),
        (126.5719, 1.61, None),
        (-9.9018, 0.9, (1.80139, 45.45)),  # 20
        (-14.1904, d21, None),
        (27.6216, 2.63, (1.618, 63.33)),
        (-17.325, 0.5, None),
        (19.0581, 3.26, (1.603, 65.44)),
        (-18.8267, 1.07, (1.7725, 49.6)),  # 25
        (12.9358, d26, None),
        (30.9093, 2.76, (1.497, 81.54)),
        (-238.196, 1.43, None),
        (-80.8143, 0.85, (1.713, 53.86)),
        (-499.9996, 7.83, None),  # 30
        (0.0, 1.0, (1.5168, 64.12)),
        (0.0, 1.5, None),
        (0.0, 1.87, (1.5168, 64.12)),
        (0.0, 0.4, None),
        (0.0, 0.7, (1.5168, 64.12)),  # 35
        (0.0, d36, None),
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
