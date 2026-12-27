"""US11106023B2/example-2: zoom lens, 14 elements, 24.72 to 67.9 mm, f/4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d22, d26, d28
    1: (24.72, 4.0, 43.6, 1.607, 23.402, 4.665, 8.519, 13.385, 0.1),
    2: (46.31, 4.0, None, 15.176, 8.272, 9.193, 3.992, 27.544, 0.099),
    3: (67.9, 4.0, None, 31.798, 2.87, 11.184, 2.0, 33.962, 0.099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 2.31089e-05, 3.91931e-08, 8.80919e-12, 3.83889e-13),
    11: (0.0, -6.11034e-06, 4.6553e-09, -7.97458e-11, 3.48297e-13),
    22: (0.0, 1.49147e-05, -1.52664e-08, -4.38703e-11, -3.36461e-14),
    24: (0.0, 3.38657e-06, 2.7877e-08, 3.43065e-11, 1.67177e-13),
}  # fmt: skip


def rows(d3, d9, d18, d22, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.32483, 2.15, (1.84666, 23.8)),  # 1
        (47.40907, 8.4, (1.755, 52.3)),
        (322.63295, d3, None),
        (400.0, 1.8, (1.74353, 49.5)),
        (16.36859, 9.475, None),  # 5
        (-167.05753, 2.029, (1.755, 52.3)),
        (52.89355, 0.797, None),
        (36.08835, 4.01, (2.00069, 25.5)),
        (256.44936, d9, None),
        (0.0, 1.5, None),  # 10: stop
        (25.91417, 3.857, (1.55332, 71.7)),
        (-275.22572, 1.078, None),
        (51.71743, 1.0, (1.83481, 42.7)),
        (21.38295, 4.402, (1.618, 63.3)),
        (-80.10599, 3.539, None),  # 15
        (-29.70942, 1.0, (1.816, 46.6)),
        (18.35723, 5.582, (1.59349, 67)),
        (-21.31475, d18, None),
        (-21.9883, 1.0, (1.7495, 35.2)),
        (-53.12352, 0.1, None),  # 20
        (62.90338, 5.816, (1.62263, 58.2)),
        (-25.22856, d22, None),
        (-35.90246, 3.521, (1.62263, 58.2)),
        (-23.0, 6.177, None),
        (-23.30716, 1.5, (1.618, 63.3)),  # 25
        (150.39447, d26, None),
        (0.0, 1.6, (1.5168, 64.1)),
        (0.0, d28, None),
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
    # From surface 26, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
