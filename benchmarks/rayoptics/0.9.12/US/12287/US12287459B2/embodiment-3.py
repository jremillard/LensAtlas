"""US12287459B2/embodiment-3: seven-element wide-angle lens, object at 5 m. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618
OBJECT_DISTANCE = 5000.0
EPD = 3.155 / 1.64
HALF_FIELD = 56.0

L1 = (1.755, 52.32)
L2 = L5 = (1.946, 17.94)
L3 = L6 = (1.593, 68.34)
L4 = L7 = (1.835, 42.73)

ROWS = [  # radius (0 is flat), thickness, glass
    (8.524008484, 1.013, L1),
    (2.571020153, 2.362, None),
    (8.978686838, 1.0, L2),
    (6.145629393, 0.219, None),
    (0.0, 0.104, None),
    (-19.61687006, 4.964, L3),
    (-5.319766826, 0.12, None),
    (16.21585425, 3.876, L4),
    (-14.60378116, 1.594, None),
    (11.36053902, 1.001, L5),  # cemented to the next element
    (4.371465224, 2.846, L6),
    (50.0, 0.05, None),
    (9.627529247, 1.61, L7),
    (36.33531784, 0.242, None),
    (0.0, 0.55, (1.517, 64.17)),
    (0.0, 2.453, None),
]


def build(rows, stop, epd, distance=1e10, angle=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=angle > 45
    )
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == stop:
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


out = {"f": focal_length(build(ROWS, 5, EPD, OBJECT_DISTANCE, HALF_FIELD))}
for number, first in enumerate((0, 2, 5, 7, 9, 10, 12), start=1):  # position in ROWS
    (front, thickness, glass), (back, *_) = ROWS[first : first + 2]
    element = build([(front, thickness, glass), (back, 0.0, None)], 1, 0.1)  # alone in air
    out[f"f_element{number}"] = focal_length(element)
print(json.dumps(out))
