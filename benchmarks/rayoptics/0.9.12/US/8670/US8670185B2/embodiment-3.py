"""US8670185B2/embodiment-3: zoom lens, 27 elements, 30 to 240 mm, f/2.8 to 2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d18, d26, d29, d52
    1: (30.0, 2.8, 27.4, 0.69, 95.54, 11.12, 43.168677),
    2: (60.0, 2.8, 14.53, 44.02, 42.79, 20.54, 43.176991),
    3: (90.0, 2.8, 9.8, 62.57, 20.97, 23.81, 43.160591),
    4: (120.0, 2.8, 7.38, 73.48, 10.04, 23.84, 43.134961),
    5: (240.0, 2.83, 3.71, 93.22, 3.74, 10.39, 43.078918),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-0.640245, 2.99358e-08, 1.11596e-12, 4.00444e-17, -4.27972e-21, 4.50536e-25),
    19: (21.3815, 8.72526e-07, 3.93582e-11, 1.01444e-14, 1.85555e-17, 1.22156e-18),
}  # fmt: skip


def rows(d18, d26, d29, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-6789.5, 10.5, (1.60311, 60.6)),  # 1
        (-345.13, 17.49, None),
        (-303.194, 3.3, (1.6968, 55.5)),
        (150.476, 1.08, None),
        (136.232, 8.5, (1.80809, 22.8)),  # 5
        (269.163, 13.16, None),
        (-207.861, 3.2, (1.7725, 49.6)),
        (838.802, 1.1, None),
        (209.218, 19.0, (1.60311, 60.6)),
        (-179.947, 0.2, None),  # 10
        (215.993, 3.1, (1.84666, 23.8)),
        (111.677, 2.19, None),
        (131.409, 14.5, (1.43387, 95.1)),
        (-733.25, 0.2, None),
        (174.259, 10.0, (1.43387, 95.1)),  # 15
        (-2457.684, 0.2, None),
        (102.512, 10.0, (1.497, 81.5)),
        (462.006, d18, None),
        (283.707, 1.5, (1.7725, 49.6)),
        (29.964, 10.36, None),  # 20
        (-50.86, 1.2, (1.618, 63.3)),
        (148.205, 0.15, None),
        (64.22, 8.23, (1.72047, 34.7)),
        (-50.217, 1.3, None),
        (-38.357, 1.2, (1.618, 63.3)),  # 25
        (-171.525, d26, None),
        (-74.655, 1.5, (1.755, 52.3)),
        (336.17, 3.5, (1.92286, 18.9)),
        (-648.589, d29, None),
        (0.0, 1.8, None),  # 30: stop
        (181.332, 6.2, (1.618, 63.3)),
        (-83.419, 0.2, None),
        (198.303, 4.5, (1.60311, 60.6)),
        (-213.141, 0.2, None),
        (99.366, 7.5, (1.48749, 70.2)),  # 35
        (-70.15, 1.5, (2.00069, 25.5)),
        (219.525, 0.2, None),
        (43.957, 7.5, (1.58913, 61.1)),
        (-1109.09, 22.77, None),
        (-146.133, 1.0, (1.883, 40.8)),  # 40
        (46.863, 5.0, (1.92286, 18.9)),
        (-888.361, 11.7, None),
        (-47.369, 1.0, (1.883, 40.8)),
        (48.235, 3.85, None),
        (59.723, 6.41, (1.51633, 64.1)),  # 45
        (-58.081, 2.43, None),
        (99.274, 5.61, (1.48749, 70.2)),
        (-72.716, 6.89, None),
        (65.651, 5.08, (1.48749, 70.2)),
        (-173.806, 4.6, None),  # 50
        (-46.195, 1.3, (1.80518, 25.4)),
        (-88.691, d52, None),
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
