"""US10678030B2/example-4: zoom lens, 16 elements, 68.7 to 294 mm, f/4.7 to 6.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d21, d26, d28
    1: (68.7, 4.7, 11.87, 4.0, 30.492, 3.686, 19.668, 38.513594),
    2: (100.0, 4.73, None, 30.052, 24.393, 4.454, 18.899, 38.71613),
    3: (294.0, 6.06, None, 63.492, 2.0, 2.923, 20.43, 64.518144),
}


def rows(d5, d10, d21, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (102.5193, 5.542, (1.5168, 63.88)),  # 1
        (-366.1796, 0.2, None),
        (90.4094, 1.5, (1.62004, 36.4)),
        (37.8518, 7.229, (1.5168, 63.88)),
        (144.7539, d5, None),  # 5
        (-163.5053, 1.0, (1.6968, 55.52)),
        (20.5835, 3.475, (1.80518, 25.45)),
        (48.1602, 2.598, None),
        (-47.4086, 1.0, (1.7725, 49.62)),
        (4634.357, d10, None),  # 10
        (57.6094, 3.843, (1.58913, 61.22)),
        (-66.7307, 0.2, None),
        (36.4629, 4.709, (1.48749, 70.31)),
        (-48.7603, 1.0, (1.801, 34.92)),
        (206.1449, 1.786, None),  # 15
        (0.0, 16.497, None),  # 16: stop
        (55.1101, 1.0, (1.801, 34.92)),
        (19.3181, 4.785, (1.48749, 70.31)),
        (-100.3387, 0.2, None),
        (26.0254, 2.707, (1.62004, 36.4)),  # 20
        (57.5286, d21, None),
        (-201.997, 3.376, (1.64769, 33.73)),
        (-22.7237, 1.0, (1.56883, 56)),
        (29.2295, 1.172, None),
        (34.9681, 1.0, (1.79952, 42.09)),  # 25
        (26.1166, d26, None),
        (39.9439, 2.135, (1.62004, 36.4)),
        (60.0, d28, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
