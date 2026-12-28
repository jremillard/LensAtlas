"""US8451542B2/embodiment-4: zoom lens, 17 elements, 102.999 to 290.963 mm, f/4.1 to 5.77.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d8, d21, d26, d32
    1: (102.9987, 4.10049, 5.9664, 37.4204, 3.3295, 16.3267, 3.7231, 15.585585),
    2: (173.1272, 5.20062, 3.5578, 57.8916, 5.5053, 7.7441, 0.9871, 28.122417),
    3: (290.9632, 5.77047, 2.1267, 76.4256, 2.0158, 0.9466, 0.9701, 49.474566),
}


def rows(d5, d8, d21, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (99.5731, 5.0, (1.48749, 70.4)),  # 1
        (-3147.6625, 0.2, None),
        (72.1667, 1.3024, (1.64769, 33.8)),
        (43.2559, 7.0, (1.497, 81.6)),
        (159.9829, d5, None),  # 5
        (35.5714, 0.8, (1.60323, 42.5)),
        (18.9398, 3.9113, (1.5168, 64.2)),
        (229.2356, d8, None),
        (-69.7693, 0.8, (1.6968, 55.5)),
        (18.0943, 0.7769, None),  # 10
        (39.9881, 1.5862, (1.7859, 43.9)),
        (21.4328, 0.9475, None),
        (24.1907, 3.0098, (1.94595, 18)),
        (48.9813, 1.7033, None),
        (0.0, 9.5848, None),  # 15: stop
        (32.5227, 5.3679, (1.497, 81.6)),
        (-33.2287, 0.2, None),
        (37.7992, 0.8, (1.69895, 30)),
        (16.062, 1.1178, None),
        (17.749, 4.6896, (1.497, 81.6)),  # 20
        (-48.619, d21, None),
        (47.3034, 0.8, (1.7859, 43.9)),
        (16.9838, 1.2024, None),
        (-99.8074, 2.5533, (1.7552, 27.5)),
        (-12.3864, 0.8, (1.72916, 54.7)),  # 25
        (33.7642, d26, None),
        (20.5941, 4.7392, (1.497, 81.6)),
        (-23.017, 3.9352, None),
        (-17.0786, 0.8, (1.91082, 35.2)),
        (-69.5797, 0.4474, None),  # 30
        (50.2386, 3.3404, (1.6727, 32.2)),
        (-672.9237, d32, None),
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
