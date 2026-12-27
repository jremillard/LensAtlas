"""US11221463B2/example-6: zoom lens, 14 elements, 8.17 to 24.51 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d9, d11, d21
    1: (8.17, 4.08, 57.205, 26.87, 23.23, 1.0),
    2: (14.15, 4.08, None, 8.8, 13.75, 16.03),
    3: (24.51, 4.08, None, 1.65, 4.19, 38.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.00138e-05, -1.07333e-07, 1.35454e-10, -3.01279e-13),
    4: (-0.787, 1.61586e-06, -7.85133e-08, -3.61497e-10, 7.87373e-13),
    10: (0.0, -7.50671e-06, 9.04725e-08, 0.0, 0.0),
    11: (0.0, -1.4548e-07, 9.2358e-08, 0.0, 0.0),
    13: (0.0, -2.91531e-06, 2.76021e-08, -1.2732e-12, 0.0),
    14: (0.0, 6e-05, 1.02479e-07, 5.41004e-11, 0.0),
    22: (0.0, 1.5229e-06, 1.82822e-07, 0.0, 0.0),
    23: (0.0, 3e-05, 1.81443e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d11, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (212.452, 2.4, (1.7725, 49.6)),  # 1
        (22.17, 0.2, None),
        (19.826, 2.0, (1.7432, 49.34)),
        (11.685, 13.3, None),
        (-54.599, 1.8, (1.437, 95.1)),  # 5
        (50.861, 4.8, (1.90043, 37.37)),
        (-56.165, 1.5, None),
        (-33.708, 1.0, (1.59522, 67.74)),
        (148.314, d9, None),
        (33.363, 2.5, (1.55332, 71.68)),  # 10
        (429.831, d11, None),
        (0.0, 1.3, None),  # 12: stop
        (16.836, 12.15, (1.497, 81.54)),
        (-85.176, 0.3, None),
        (52.642, 1.7, (1.437, 95.1)),  # 15
        (-36.823, 1.0, (1.816, 46.62)),
        (18.687, 0.9, None),
        (21.198, 2.5, (1.497, 81.61)),
        (-19.375, 0.9, (1.816, 46.62)),
        (51.22, 3.53, (1.54072, 47.23)),  # 20
        (-16.466, d21, None),
        (51.776, 4.0, (1.4971, 81.56)),
        (-38.376, 0.94, None),
        (-75.943, 1.5, (2.001, 29.13)),
        (44368.709, 16.51, None),  # 25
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
