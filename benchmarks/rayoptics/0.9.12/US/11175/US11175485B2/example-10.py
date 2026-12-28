"""US11175485B2/example-10: zoom lens, 17 elements, 72.1 to 292 mm, f/4.65 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d5, d14, d23, d27, d31
    1: (72.1, 4.65, 16.62, 2.0, 44.818, 2.0, 19.472, 38.315866),
    2: (100.0, 4.93, 11.93, 22.642, 33.757, 3.329, 18.143, 42.768347),
    3: (292.0, 5.88, 4.14, 74.835, 2.0, 2.024, 19.448, 60.312419),
}


def rows(d5, d14, d23, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (139.3408, 1.7, (1.64769, 33.73)),  # 1
        (77.5654, 9.455, (1.497, 81.73)),
        (-496.0322, 0.2, None),
        (144.5249, 3.734, (1.48749, 70.31)),
        (357.2933, d5, None),  # 5
        (142.3498, 3.303, (1.84666, 23.8)),
        (-361.0297, 1.824, None),
        (-451.322, 1.3, (1.834, 37.18)),
        (33.3045, 7.193, None),
        (35.8308, 3.147, (1.71736, 29.57)),  # 10
        (69.2532, 4.718, None),
        (-63.1663, 1.0, (1.66755, 41.87)),
        (34.7105, 3.239, (1.80518, 25.45)),
        (102.2323, d14, None),
        (73.7312, 3.697, (1.7725, 49.62)),  # 15
        (-95.2978, 0.2, None),
        (33.5557, 5.512, (1.497, 81.73)),
        (-68.5312, 1.2, (1.90366, 31.27)),
        (129.382, 1.534, None),
        (0.0, 17.193, None),  # 20: stop
        (40.0826, 1.2, (1.85026, 32.35)),
        (17.3868, 5.268, (1.56732, 42.58)),
        (-141.3282, d23, None),
        (297.2824, 2.624, (1.64769, 33.73)),
        (-42.2438, 0.835, None),  # 25
        (-48.9103, 1.0, (1.7725, 49.62)),
        (31.0082, d27, None),
        (-22.3095, 1.3, (1.6968, 55.52)),
        (-31.0148, 0.2, None),
        (73.8865, 3.135, (1.801, 34.92)),  # 30
        (3043.5154, d31, None),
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
