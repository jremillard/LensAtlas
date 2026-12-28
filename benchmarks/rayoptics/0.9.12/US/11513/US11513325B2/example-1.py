"""US11513325B2/example-1: zoom lens, 18 elements, 26.586 to 36.326 mm, f/2.5 to 2.52. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 4000.0
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d15, d21, d39, d45
    1: (26.586, 2.4994, 33.9358, 84.2517, 2.0, 16.5, 1.00903),
    2: (30.9495, 2.50721, None, 49.4763, 36.4577, 19.3592, 1.01425),
    3: (36.326, 2.52404, None, 3.0, 60.0946, 25.3043, 1.00048),
}


def rows(d15, d21, d39, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (107.7804, 3.5, (1.8081, 22.8)),  # 1
        (53.9642, 12.672, None),
        (149.5133, 8.0882, (1.80518, 25.5)),
        (-1854.881, 2.0, None),
        (165.8876, 4.5888, (1.80518, 25.5)),  # 5
        (446.5199, 0.2, None),
        (125.8501, 2.8, (1.72916, 54.7)),
        (45.7108, 9.6235, None),
        (586.5011, 2.5, (1.497, 81.6)),
        (54.586, 14.0541, None),  # 10
        (-52.6663, 2.5, (1.497, 81.6)),
        (174.2161, 10.4881, None),
        (151.9581, 16.8443, (1.5168, 64.2)),
        (-60.2478, 22.1387, None),
        (0.0, d15, None),  # 15
        (73.4997, 3.6209, (1.497, 81.6)),
        (124.752, 5.3826, None),
        (297.8123, 2.2, (1.57501, 41.5)),
        (72.758, 1.6903, None),
        (101.1657, 6.477, (1.497, 81.6)),  # 20
        (-172.312, d21, None),
        (0.0, 2.7512, None),  # 22: stop
        (-69.9763, 2.0, (1.48749, 70.2)),
        (98.9857, 2.3859, None),
        (144.4798, 3.6956, (1.5927, 35.4)),  # 25
        (-142.221, 21.2704, None),
        (0.0, 30.0, None),
        (-9247.758, 5.2234, (1.5927, 35.4)),
        (-100.7247, 7.0956, None),
        (74.511, 9.5797, (1.4586, 90.2)),  # 30
        (-153.1681, 1.038, None),
        (-220.7067, 2.2, (1.83481, 42.7)),
        (65.3885, 2.7484, None),
        (110.6561, 10.6654, (1.437, 95.1)),
        (-67.9125, 1.2535, None),  # 35
        (-60.1232, 2.2, (1.738, 32.3)),
        (-128.2076, 0.2, None),
        (90.6134, 11.0311, (1.4586, 90.2)),
        (-98.8335, d39, None),
        (0.0, 91.0, (1.5168, 64.2)),  # 40
        (0.0, 1.0, None),
        (0.0, 1.0, (1.47401, 65.4)),
        (0.0, 1.0, None),
        (0.0, 3.0, (1.50847, 61.2)),
        (0.0, d45, None),  # 45
    ]


def build(table, epd, angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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
    lens = build(table, focal / f_number, angle or 0.0, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(build(table, focal / f_number, 0.0)).bfl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
