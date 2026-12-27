"""US11314065B2/example-4: zoom lens, 13 elements, 6.18 to 121.64 mm, f/2.06 to 4.12. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d17, d19, d25
    1: (6.18, 2.06, 36.1, 1.33, 38.93, 12.92, 11.86, 1.56, 10.65),
    2: (36.34, 3.5, None, 27.47, 12.8, 1.4, 4.22, 13.55, 17.82),
    3: (121.64, 4.12, None, 38.67, 1.6, 1.4, 1.84, 25.46, 8.3),
}

ASPHERES = {  # surface: K, A4
    14: (-0.474092, -1.81897e-05),
    15: (0.0, 2.30026e-05),
}  # fmt: skip


def rows(d5, d12, d13, d17, d19, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (62.049, 1.41, (1.90366, 31.3)),  # 1
        (38.941, 6.12, (1.497, 81.5)),
        (-295.843, 0.17, None),
        (36.416, 3.83, (1.497, 81.5)),
        (189.824, d5, None),  # 5
        (-242.316, 0.76, (1.83481, 42.7)),
        (11.487, 5.22, None),
        (-24.26, 2.23, (1.963, 24.1)),
        (-13.676, 0.62, (1.804, 46.5)),
        (66.385, 0.17, None),  # 10
        (27.28, 1.85, (1.963, 24.1)),
        (123.907, d12, None),
        (0.0, d13, None),  # 13: stop
        (11.895, 5.8, (1.55332, 71.7)),
        (-64.584, 1.51, None),  # 15
        (23.255, 1.17, (1.69895, 30.1)),
        (9.934, d17, None),
        (23.741, 1.35, (1.48749, 70.2)),
        (208.387, d19, None),
        (20.064, 1.77, (1.60311, 60.6)),  # 20
        (-834.502, 0.39, None),
        (-45.052, 0.6, (1.60342, 38)),
        (16.327, 1.93, None),
        (17.162, 2.96, (1.48749, 70.2)),
        (-30.77, d25, None),  # 25
        (0.0, 0.92, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
