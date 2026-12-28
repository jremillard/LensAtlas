"""US11703669B2/example-11: zoom lens, 15 elements, 4.82 to 144.6 mm, f/2.06 to 4.64. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d11, d17, d24, d27, d31
    1: (4.82, 2.06, 34.4, 0.63, 44.2, 12.19, 3.2, 1.01121),
    2: (43.04, 4.06, 4.38, 30.49, 7.38, 7.45, 14.89, 1.022513),
    3: (144.6, 4.64, 1.31, 37.95, 1.47, 18.53, 2.27, 1.002355),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    12: (53.864, -3.52212e-06, -3.26475e-07, -2.02694e-09, 0.0, 0.0, 0.0, -3.94506e-17),
    19: (-0.0135366, -6.91436e-05, -4.01294e-07, -3.17213e-09, 0.0, 0.0, 0.0, -4.0912e-16),
    20: (21.5775, 5.97262e-05, 1.67368e-08, 8.51531e-10, 0.0, 0.0, 0.0, -4.45716e-16),
    25: (5.72628, -8.90959e-05, 2.00541e-07, -3.90543e-08, 0.0, 0.0, 0.0, 2.41326e-14),
}  # fmt: skip


def rows(d11, d17, d24, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (156.12, 1.8, (1.90525, 35)),  # 1
        (51.549, 6.07, (1.497, 81.5)),
        (-253.579, 0.17, None),
        (51.153, 1.38, (1.95906, 17.5)),
        (58.369, 0.17, None),  # 5
        (55.995, 3.03, (1.497, 81.5)),
        (517.843, 0.17, None),
        (33.961, 1.21, (1.8105, 22.7)),
        (28.723, 0.17, None),
        (28.811, 3.75, (1.48424, 84.3)),  # 10
        (100.591, d11, None),
        (67.95, 0.68, (1.95375, 32.3)),
        (8.267, 4.83, None),
        (-14.285, 0.67, (1.69699, 55.5)),
        (28.314, 0.43, None),  # 15
        (22.745, 2.04, (1.95906, 17.5)),
        (-98.785, d17, None),
        (0.0, 1.48, None),  # 18: stop
        (10.01, 4.45, (1.53775, 74.7)),
        (-55.844, 1.64, None),  # 20
        (29.083, 0.92, (1.93291, 33.7)),
        (9.323, 0.93, None),
        (15.147, 3.48, (1.5578, 45.1)),
        (269.455, d24, None),
        (20.244, 4.5, (1.55332, 71.7)),  # 25
        (-9.304, 3.3, (1.66664, 35.4)),
        (-23.786, d27, None),
        (3288.165, 1.06, (1.903, 19.4)),
        (172.612, 2.78, None),
        (0.0, 1.0, (1.51633, 64.1)),  # 30
        (0.0, d31, None),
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
