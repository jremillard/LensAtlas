"""US8867145B2/embodiment-3: zoom lens, 12 elements, 14.4 to 43.416 mm, f/3.62 to 5.57. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d24
    1: (14.4002, 3.62449, 39.8403, 0.4, 3.4065, 12.3305, 23.484125),
    2: (25.0041, 4.8351, None, 7.3024, 3.1847, 5.6573, 33.569305),
    3: (43.4162, 5.56588, None, 18.718, 4.1065, 1.6, 44.184036),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 1.39196e-05, -8.50233e-08, -2.35288e-09, 0.0),
    19: (0.0, 5.70926e-04, -7.94359e-07, 4.53692e-08, -1.69327e-10),
    20: (0.0, 5.49448e-04, 1.12374e-07, 3.79362e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.3226, 1.2, (1.84666, 23.8)),  # 1
        (26.9484, 1.423, None),
        (27.4133, 5.3674, (1.58913, 61.3)),
        (-3741.8066, d4, None),
        (62.2682, 0.7, (1.7725, 49.6)),  # 5
        (9.1927, 5.02, None),
        (-59.9366, 0.7, (1.7725, 49.6)),
        (18.7173, 0.15, None),
        (14.4193, 3.7209, (1.71736, 29.5)),
        (-33.1666, d10, None),  # 10
        (-17.1401, 0.7, (1.52996, 55.8)),
        (-244.9155, d12, None),
        (204.2579, 1.5, (1.713, 53.9)),
        (-53.7327, 1.5, None),
        (0.0, 0.5, None),  # 15: stop
        (15.7019, 3.2368, (1.62299, 58.1)),
        (-14.7042, 0.7, (1.8061, 33.3)),
        (435.018, 6.9035, None),
        (-236.8685, 1.3475, (1.52996, 55.8)),
        (-90.5584, 1.6115, None),  # 20
        (17.2604, 3.6107, (1.48749, 70.4)),
        (-13.9354, 0.6596, None),
        (-11.0142, 0.8, (1.7725, 49.6)),
        (-51.0664, d24, None),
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
