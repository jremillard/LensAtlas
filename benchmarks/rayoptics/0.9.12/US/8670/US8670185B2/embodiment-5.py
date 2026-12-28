"""US8670185B2/embodiment-5: zoom lens, 27 elements, 30 to 240.01 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d18, d26, d29, d33, d52
    1: (30.0, 2.8, 27.4, 0.69, 95.62, 11.12, 1.8, 45.418351),
    2: (61.04, 2.8, 14.29, 41.94, 37.16, 25.5, 4.63, 45.424335),
    3: (89.49, 2.8, 9.86, 57.63, 13.89, 30.34, 7.36, 45.421603),
    4: (121.39, 2.8, 7.3, 68.51, 3.1, 29.52, 8.1, 45.411409),
    5: (240.01, 2.8, 3.71, 87.53, 17.85, 2.04, 1.8, 45.368895),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-1.62375, 8.55946e-09, 1.49002e-12, -1.39032e-16, 7.10924e-20, -1.33389e-23),
    19: (79.5373, 1.99377e-07, -6.8668e-10, 1.26008e-13, 1.08551e-16, -1.49475e-18),
}  # fmt: skip


def rows(d18, d26, d29, d33, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-6789.5, 10.5, (1.60311, 60.6)),  # 1
        (-331.597, 15.17, None),
        (-286.734, 3.3, (1.6968, 55.5)),
        (146.943, 1.08, None),
        (130.643, 7.91, (1.80809, 22.8)),  # 5
        (227.276, 14.48, None),
        (-189.724, 3.2, (1.7725, 49.6)),
        (1008.616, 1.1, None),
        (218.041, 17.5, (1.60311, 60.6)),
        (-173.67, 0.2, None),  # 10
        (208.854, 3.1, (1.84666, 23.8)),
        (112.833, 2.07, None),
        (133.357, 14.84, (1.43387, 95.1)),
        (-452.051, 0.2, None),
        (168.804, 9.45, (1.43387, 95.1)),  # 15
        (-3065.086, 0.2, None),
        (99.72, 10.89, (1.497, 81.5)),
        (523.59, d18, None),
        (230.232, 1.5, (1.7725, 49.6)),
        (30.651, 10.77, None),  # 20
        (-48.977, 1.2, (1.618, 63.3)),
        (127.503, 0.15, None),
        (64.327, 9.08, (1.72047, 34.7)),
        (-44.465, 1.33, None),
        (-35.281, 1.2, (1.618, 63.3)),  # 25
        (-183.716, d26, None),
        (-93.624, 1.5, (1.755, 52.3)),
        (575.613, 3.5, (1.92286, 18.9)),
        (-474.068, d29, None),
        (924.013, 5.04, (1.618, 63.3)),  # 30
        (-76.462, 0.2, None),
        (195.717, 3.36, (1.60311, 60.6)),
        (-774.105, d33, None),
        (0.0, 2.0, None),  # 34: stop
        (57.778, 7.64, (1.48749, 70.2)),  # 35
        (-90.744, 1.5, (2.00069, 25.5)),
        (122.152, 0.2, None),
        (41.057, 7.04, (1.58913, 61.1)),
        (748.56, 20.54, None),
        (-1351.796, 1.0, (1.883, 40.8)),  # 40
        (53.351, 3.65, (1.92286, 18.9)),
        (-634.824, 9.07, None),
        (-42.932, 1.0, (1.883, 40.8)),
        (46.969, 5.31, None),
        (59.871, 5.89, (1.51633, 64.1)),  # 45
        (-56.336, 0.15, None),
        (93.037, 6.07, (1.48749, 70.2)),
        (-46.166, 5.79, None),
        (72.479, 3.15, (1.48749, 70.2)),
        (131.64, 5.46, None),  # 50
        (-30.964, 1.3, (1.80518, 25.4)),
        (-45.224, d52, None),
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
