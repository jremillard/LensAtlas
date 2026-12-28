"""US10310241B2/table-9: zoom lens, 14 elements, 56.497 to 290.4 mm, f/4.6 to 6.52. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d11, d23, d27
    1: (56.497, 4.6, 14.6, 2.4, 45.623, 5.252, 49.000752),
    2: (105.725, 4.96, 7.6, 46.685, 23.956, 9.966, 49.723822),
    3: (290.4, 6.52, 2.8, 93.054, 3.0, 3.3, 81.623355),
}


def rows(d6, d11, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.233, 5.94, (1.56384, 60.67)),  # 1
        (2154.156, 0.15, None),
        (198.53, 1.695, (1.65412, 39.68)),
        (53.924, 1.018, None),
        (64.003, 6.793, (1.48749, 70.24)),  # 5
        (351.929, d6, None),
        (-122.68, 1.2, (1.72, 41.98)),
        (23.598, 3.29, (1.84666, 23.78)),
        (145.444, 2.0, None),
        (-85.911, 1.1, (1.834, 37.16)),  # 10
        (104.904, d11, None),
        (85.156, 3.22, (1.60311, 60.64)),
        (-100.708, 0.2, None),
        (31.321, 4.92, (1.43875, 94.94)),
        (-69.807, 1.2, (1.8061, 33.27)),  # 15
        (264.365, 2.7, None),
        (0.0, 15.347, None),  # 17: stop
        (63.407, 1.1, (1.8061, 33.27)),
        (28.316, 1.524, None),
        (196.667, 4.54, (1.58913, 61.13)),  # 20
        (-70.259, 0.2, None),
        (27.416, 3.73, (1.58313, 59.37)),
        (149.019, d23, None),
        (-1112.327, 2.11, (1.78472, 25.68)),
        (-59.735, 1.97, None),  # 25
        (-53.548, 1.0, (1.6968, 55.53)),
        (38.046, d27, None),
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
