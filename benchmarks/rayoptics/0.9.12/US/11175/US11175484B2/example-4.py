"""US11175484B2/example-4: zoom lens, 17 elements, 72.1 to 194 mm, f/4.14 to 4.17. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d26, d30
    1: (72.1, 4.14, 16.65, 2.0, 52.654, 3.0, 77.519239),
    2: (99.7, 4.17, 11.92, 20.205, 34.449, 5.81, 74.708391),
    3: (194.0, 4.17, 6.1, 52.654, 2.0, 5.41, 75.110165),
}


def rows(d5, d12, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (122.9116, 5.364, (1.48749, 70.31)),  # 1
        (642.7135, 0.2, None),
        (93.736, 1.7, (1.8061, 33.34)),
        (60.6328, 10.593, (1.497, 81.73)),
        (4543.6426, d5, None),  # 5
        (289.414, 1.0, (1.7725, 49.62)),
        (37.2424, 9.821, None),
        (38.9626, 3.72, (1.84666, 23.8)),
        (91.2165, 1.0, (1.804, 46.6)),
        (52.4749, 3.56, None),  # 10
        (-100.3987, 1.0, (1.60311, 60.69)),
        (253.6299, d12, None),
        (44.5612, 5.223, (1.66446, 35.87)),
        (-90.1338, 0.2, None),
        (59.0915, 5.257, (1.497, 81.73)),  # 15
        (-42.3802, 1.0, (1.902, 25.26)),
        (593.6378, 1.136, None),
        (0.0, 6.982, None),  # 18: stop
        (-54.8344, 3.877, (1.80518, 25.45)),
        (-21.3112, 1.42, (1.66755, 41.87)),  # 20
        (63.0651, 4.382, None),
        (-154.1165, 1.0, (1.90366, 31.27)),
        (34.7644, 5.687, (1.603, 65.44)),
        (-40.7282, 0.2, None),
        (46.6093, 4.036, (1.804, 46.6)),  # 25
        (-182.7333, d26, None),
        (191.1371, 2.7, (1.84666, 23.8)),
        (-192.1184, 1.091, None),
        (-151.1748, 1.0, (1.61772, 49.81)),
        (34.1179, d30, None),  # 30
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
