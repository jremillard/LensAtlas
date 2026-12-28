"""US9753262B2/example-10: zoom lens, 10 elements, 12.87 to 48.65 mm, f/2.8 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15, d19, d21
    1: (12.87, 2.8, 35.47, 29.1, 5.86, 1.92, 1.6, 2.99, 0.8),
    2: (22.92, 3.5, 24.54, 11.05, 4.51, 2.75, 4.12, 3.67, 6.49),
    3: (48.65, 5.0, 13.02, 0.23, 2.38, 5.07, 10.27, 14.3, 8.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.00823e-05, -1.57006e-07, 2.26494e-10),
    2: (0.0, -1.03596e-05, 2.20297e-07, -1.61008e-09),
    3: (0.0, -5.52506e-06, 1.62466e-07, -2.01311e-10),
    6: (-1.09851, 1.73912e-06, 2.45034e-08, 0.0),
    7: (0.0, 4.19774e-06, 2.73507e-08, 0.0),
    13: (0.0, 0.0, 5.7363e-08, 9.30443e-10),
    18: (0.0, -5.298e-05, 1.42281e-06, -1.73106e-08),
    19: (0.0, -1.26377e-05, 1.1415e-06, -1.34628e-08),
}  # fmt: skip


def rows(d4, d11, d13, d15, d19, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-38.276, 1.0, (1.85135, 40.1)),  # 1
        (16.381, 3.0, None),
        (48.915, 2.13, (2.00178, 19.3)),
        (-350.0, d4, None),
        (0.0, -0.1, None),  # 5
        (21.227, 3.16, (1.76773, 42.1)),
        (-78.169, 0.5, None),
        (15.085, 3.05, (1.59895, 60.6)),
        (255.766, 0.5, (1.86464, 25.2)),
        (14.543, 4.83, None),  # 10
        (0.0, d11, None),  # 11: stop
        (26.392, 3.1, (1.61004, 58.5)),
        (-26.476, d13, None),
        (-18.482, 1.0, (1.84792, 31.1)),
        (-42.46, d15, None),  # 15
        (32.191, 1.78, (1.48749, 70.2)),
        (557.9, 1.36, None),
        (-26.567, 0.7, (1.85135, 40.1)),
        (43.595, d19, None),
        (58.781, 4.0, (1.9285, 32.3)),  # 20
        (-60.35, d21, None),
        (0.0, 1.55, (1.51633, 64.1)),
        (0.0, 3.31, None),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
