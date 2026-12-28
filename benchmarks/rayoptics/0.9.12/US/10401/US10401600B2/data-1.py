"""US10401600B2/data-1: zoom lens, 26 elements, 7.75 to 158.92 mm, f/1.97 to 2.69. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d18, d20, d27, d30
    1: (7.75, 1.97, 35.36, 1.06, 5.54, 53.58, 4.85),
    2: (13.77, 1.96, 21.77, 18.37, 6.59, 32.97, 7.11),
    3: (46.92, 1.96, 6.69, 40.29, 8.37, 6.35, 10.02),
    4: (116.35, 1.97, 2.71, 48.43, 9.38, 1.56, 5.66),
    5: (158.92, 2.69, 1.98, 50.08, 9.63, 3.33, 2.0),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    19: (-402.6, -2.24483e-05, 1.92602e-05, -1.22124e-06, 2.75811e-08, 5.18689e-09, -2.58446e-10, -2.47951e-11, 1.42778e-12, 5.26893e-14, -3.17834e-15),
    24: (2.9555, 3.42571e-05, 9.6255e-06, 1.56729e-06, -7.35957e-08, 2.67159e-10, -5.17167e-10, 1.27909e-10, -1.5815e-12, -9.90718e-13, 6.22703e-14),
}  # fmt: skip


def rows(d18, d20, d27, d30):
    """Surfaces 1 to 51: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1152.736, 3.12, (1.7725, 49.6)),  # 1
        (192.605, 12.2, None),
        (-246.653, 2.9, (1.64, 60.1)),
        (253.577, 1.84, None),
        (303.963, 6.46, (1.618, 63.3)),  # 5
        (-1045.903, 0.15, None),
        (321.283, 2.6, (1.80518, 25.4)),
        (111.113, 0.16, None),
        (112.568, 15.62, (1.43387, 95.1)),
        (-204.208, 18.85, None),  # 10
        (180.807, 7.2, (1.5924, 68.3)),
        (-1235.29, 0.15, None),
        (128.104, 8.61, (1.43387, 95.1)),
        (-2177.868, 0.15, None),
        (90.778, 8.8, (1.43387, 95.1)),  # 15
        (407.678, 0.15, None),
        (65.696, 6.77, (1.5924, 68.3)),
        (148.128, d18, None),
        (197.626, 1.0, (1.883, 40.8)),
        (16.351, d20, None),  # 20
        (-483.188, 6.33, (1.80809, 22.8)),
        (-16.325, 0.75, (1.816, 46.6)),
        (41.729, 0.15, None),
        (43.678, 5.1, (1.56732, 42.8)),
        (-28.227, 2.19, None),  # 25
        (-17.307, 0.75, (1.883, 40.8)),
        (-38.182, d27, None),
        (-25.618, 0.75, (1.816, 46.6)),
        (56.076, 3.55, (1.92286, 21.3)),
        (-273.516, d30, None),  # 30
        (0.0, 0.84, None),  # 31: stop
        (567.106, 4.26, (1.67003, 47.2)),
        (-36.836, 0.14, None),
        (-128.999, 3.77, (1.51823, 58.9)),
        (-55.204, 0.16, None),  # 35
        (48.439, 8.02, (1.48749, 70.2)),
        (-35.593, 1.15, (1.883, 40.8)),
        (-270.114, 35.3, None),
        (58.257, 5.27, (1.48749, 70.2)),
        (-49.331, 0.36, None),  # 40
        (-135.051, 1.0, (1.883, 40.8)),
        (24.333, 5.81, (1.58913, 61.1)),
        (-1544.478, 0.5, None),
        (65.713, 6.06, (1.50127, 56.5)),
        (-31.235, 1.0, (1.883, 40.8)),  # 45
        (-123.778, 2.28, None),
        (46.635, 4.83, (1.51633, 64.1)),
        (-80.164, 4.5, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),  # 50
        (0.0, 12.12, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 48, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[47:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
