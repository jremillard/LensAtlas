"""US9581791B1/embodiment-7: wide-angle lens, 6 elements, 4.156 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.156 / 2.8
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.49320912, 2.0, (1.835, 42.7)),  # 1
    (4.69436922, 6.547, None),
    (7.72680755, 0.5, (1.555, 58.91)),
    (4.108930752, 0.494, None),
    (7.229317316, 4.0, (1.847, 23.8)),  # 5
    (7.366242642, 0.374, None),
    (0.0, 0.1, None),  # 7: stop
    (6.914164968, 3.713, (1.835, 42.7)),
    (-7.151532421, 0.36, None),
    (16.30982058, 2.488, (1.609, 53.53)),  # 10
    (-3.202837951, 3.784, (1.847, 23.8)),
    (-101.2926313, 0.129, None),
    (0.0, 1.5, (1.517, 64.13)),
    (0.0, 4.01, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 5: 10, 6: 11}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
