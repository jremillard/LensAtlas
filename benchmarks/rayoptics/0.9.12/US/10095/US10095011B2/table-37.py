"""US10095011B2/table-37: zoom lens, 18 elements, 16.48 to 48.5 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d22, d32
    1: (16.48, 2.9, 42.0, 2.828, 20.819, 7.37, 37.500467),
    2: (28.36, 2.9, 26.8, 16.386, 8.414, 3.135, 51.89116),
    3: (48.5, 2.9, 16.3, 31.349, 1.1, 1.0, 69.888641),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.899e-05, -3.814e-08, 2.039e-10, -5.984e-13, 9.993e-16),
    18: (0.0, -2.121e-06, -2.383e-09, -9.869e-12, 4.086e-14, 0.0),
    27: (0.0, 2.609e-05, 8.252e-09, 4.088e-11, -7.864e-14, 0.0),
}  # fmt: skip


def rows(d5, d15, d22, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (418.75, 1.5, (1.84666, 23.8)),  # 1
        (144.994, 4.61, (1.734, 51.5)),
        (502.019, 0.15, None),
        (58.067, 5.007, (1.741, 52.7)),
        (147.543, d5, None),  # 5
        (69.715, 0.3, (1.52972, 42.7)),
        (48.179, 1.2, (1.883, 40.8)),
        (15.372, 10.514, None),
        (-37.583, 1.0, (1.883, 40.8)),
        (54.399, 0.388, None),  # 10
        (40.915, 4.998, (1.65412, 39.7)),
        (-30.956, 1.994, None),
        (-19.018, 1.0, (1.72916, 54.7)),
        (105.592, 3.578, (1.84666, 23.8)),
        (-44.163, d15, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (50.343, 5.005, (1.7725, 49.5)),
        (-75.246, 0.2, None),
        (35.796, 4.915, (1.43875, 95)),
        (-121.993, 2.507, None),  # 20
        (-34.785, 1.322, (1.83481, 42.7)),
        (87.172, d22, None),
        (36.075, 6.579, (1.497, 81.6)),
        (-41.808, 1.797, None),
        (1099.164, 3.0, (1.84666, 23.8)),  # 25
        (76.179, 0.5, (1.52972, 42.7)),
        (434.172, 2.161, None),
        (-65.959, 1.2, (1.90366, 31.3)),
        (85.855, 5.867, (1.497, 81.6)),
        (-37.279, 1.0, None),  # 30
        (-258.747, 3.869, (1.72, 43.7)),
        (-41.854, d32, None),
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
