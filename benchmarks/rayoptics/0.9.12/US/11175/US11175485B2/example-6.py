"""US11175485B2/example-6: zoom lens, 18 elements, 72.1 to 292 mm, f/4.59 to 5.87. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d13, d24, d28, d32
    1: (72.1, 4.59, 16.61, 2.0, 40.383, 2.0, 15.588, 38.524313),
    2: (99.9, 4.76, 11.86, 23.304, 30.413, 3.305, 14.284, 41.023689),
    3: (292.0, 5.87, 4.11, 67.717, 2.0, 2.001, 15.587, 60.029929),
}


def rows(d5, d13, d24, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (114.5391, 5.639, (1.48749, 70.31)),  # 1
        (663.8041, 0.2, None),
        (103.9783, 1.7, (1.834, 37.18)),
        (62.4686, 8.805, (1.497, 81.73)),
        (-43979.183, d5, None),  # 5
        (146.6152, 1.0, (1.7725, 49.62)),
        (35.8241, 11.693, None),
        (37.5245, 4.696, (1.68893, 31.16)),
        (-254.6834, 1.0, (1.834, 37.18)),
        (64.6045, 5.066, None),  # 10
        (-60.5874, 1.0, (1.56883, 56)),
        (39.1203, 2.952, (1.7552, 27.57)),
        (93.1442, d13, None),
        (92.3597, 3.688, (1.804, 46.6)),
        (-87.7395, 0.2, None),  # 15
        (36.8528, 5.291, (1.497, 81.73)),
        (-63.3187, 1.2, (1.95, 29.37)),
        (264.8384, 1.289, None),
        (0.0, 19.911, None),  # 19: stop
        (52.0583, 1.2, (1.85026, 32.35)),  # 20
        (20.7485, 3.983, (1.5168, 63.88)),
        (439.3463, 0.2, None),
        (64.0215, 2.788, (1.62004, 36.4)),
        (-130.2911, d24, None),
        (-343.5287, 2.371, (1.80518, 25.45)),  # 25
        (-47.6881, 1.474, None),
        (-51.9782, 1.0, (1.7725, 49.62)),
        (29.6298, d28, None),
        (-21.036, 1.3, (1.603, 65.44)),
        (-30.1613, 0.2, None),  # 30
        (64.8879, 2.981, (1.57501, 41.51)),
        (614.9077, d32, None),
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
