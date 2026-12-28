"""US12585099B2/table-3: microscope objective, 12 elements, 6.57 mm, f/1.119. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.57 / 1.119
HALF_FIELD = 2.09

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -53.475, None),  # 1: stop
    (105.919, 1.0, (1.755, 52.34)),
    (8.942, 0.0, None),
    (8.942, 13.561, (1.9229, 18.9)),
    (7.397, 20.855, None),  # 5
    (48.946, 5.585, (1.5691, 71.3)),
    (-20.204, 0.0, None),
    (-20.204, 1.045, (1.713, 53.83)),
    (23.619, 0.0, None),
    (23.619, 11.429, (1.5503, 75.5)),  # 10
    (-19.013, 2.879, None),
    (111.823, 7.379, (1.437, 95.1)),
    (-42.672, 0.0, None),
    (-42.672, 1.017, (1.7433, 49.24)),
    (21.831, 0.0, None),  # 15
    (21.831, 4.069, (1.437, 95.1)),
    (-41.007, 26.733, None),
    (29.26, 5.812, (1.4378, 94.52)),
    (-29.294, 0.0, None),
    (-29.294, 7.233, (1.8348, 42.73)),  # 20
    (-76.699, 6.953, None),
    (40.292, 2.433, (1.5928, 68.62)),
    (600.375, 0.2, None),
    (18.576, 5.64, (1.6921, 54.54)),
    (48.665, 15.216, None),  # 25
]

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 16,
    9: 18,
    10: 20,
    11: 22,
    12: 24,
}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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
