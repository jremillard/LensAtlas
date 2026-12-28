"""US8792047B2/example-8: zoom lens, 13 elements, 4.42 to 140 mm, f/3.5 to 5.98. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d20, d22, d25
    1: (4.42, 3.5, 37.01, 0.78, 29.21, 10.34, 2.18, 3.32, 8.22),
    2: (13.4, 4.2, 16.13, 11.82, 12.36, 0.99, 5.53, 4.42, 13.88),
    3: (140.0, 5.98, 1.59, 54.64, 0.99, 0.45, 7.62, 19.39, 6.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.235062, -2.53973e-05, 1.44411e-07, 3.99784e-09, 2.62605e-10),
    14: (-115.907, 1.05998e-04, 2.39812e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (102.198, 1.65, (1.8061, 33.3)),  # 1
        (43.523, 4.27, (1.497, 81.5)),
        (-479.207, 0.18, None),
        (43.25, 3.23, (1.60311, 60.6)),
        (269.552, d5, None),  # 5
        (148.149, 0.85, (1.883, 40.8)),
        (8.622, 4.51, None),
        (-30.162, 0.7, (1.7725, 49.6)),
        (29.416, 0.2, None),
        (17.772, 2.04, (1.92286, 18.9)),  # 10
        (153.705, d11, None),
        (0.0, d12, None),  # 12: stop
        (9.42, 2.77, (1.55332, 71.7)),
        (-114.449, 1.96, None),
        (47.072, 0.6, (1.64769, 33.8)),  # 15
        (9.324, 0.35, None),
        (14.499, 0.7, (1.84666, 23.9)),
        (11.939, 1.88, (1.51633, 64.1)),
        (-21.144, 0.3, None),
        (0.0, d20, None),  # 20
        (74.328, 0.7, (1.48749, 70.2)),
        (13.662, d22, None),
        (17.336, 2.09, (1.83481, 42.7)),
        (-66.281, 0.6, (1.94595, 18)),
        (112.658, d25, None),  # 25
        (0.0, 0.8, (1.51633, 64.1)),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
