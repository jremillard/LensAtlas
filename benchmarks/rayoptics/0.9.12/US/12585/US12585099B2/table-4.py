"""US12585099B2/table-4: microscope objective, 12 elements, 4.739 mm, f/1.075. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.739 / 1.075
HALF_FIELD = 3.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -45.156, None),  # 1: stop
    (-30.946, 1.067, (1.755, 52.34)),
    (4.705, 0.0, None),
    (4.705, 2.406, (1.9229, 18.9)),
    (6.768, 19.319, None),  # 5
    (47.658, 9.624, (1.5691, 71.3)),
    (-18.522, 0.0, None),
    (-18.522, 1.086, (1.713, 53.83)),
    (27.158, 0.0, None),
    (27.158, 11.654, (1.5503, 75.5)),  # 10
    (-19.809, 5.848, None),
    (76.128, 6.699, (1.437, 95.1)),
    (-21.59, 0.0, None),
    (-21.59, 1.369, (1.7433, 49.24)),
    (48.985, 0.0, None),  # 15
    (48.985, 7.632, (1.437, 95.1)),
    (-30.604, 0.775, None),
    (63.412, 6.721, (1.4378, 94.52)),
    (-33.408, 0.0, None),
    (-33.408, 8.877, (1.8348, 42.73)),  # 20
    (-93.891, 1.558, None),
    (24.326, 6.609, (1.5928, 68.62)),
    (154.697, 0.997, None),
    (17.438, 5.953, (1.6921, 54.54)),
    (23.251, 15.5, None),  # 25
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
