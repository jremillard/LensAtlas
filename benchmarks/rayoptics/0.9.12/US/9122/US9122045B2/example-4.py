"""US9122045B2/example-4: 14-element projection zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

POSITIONS = {  # focal length, d4, d9, d12, d14, d23, d27
    1: (1.0, 1.138, 0.658, 0.515, 0.18, 0.018, -0.006573),
    2: (1.37, 0.579, 0.544, 0.396, 0.591, 0.397, -0.009346),
    3: (1.7, 0.348, 0.072, 0.552, 0.867, 0.665, -0.010459),
}


def rows(d4, d9, d12, d14, d23, d27):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 27."""
    return [
        (-3.404, 0.178, (1.491, 57.58)),
        (-13.512, 0.623, None),  # conic
        (-2.203, 0.066, (1.618, 63.33)),
        (2.067, d4, None),
        (8.858, 0.182, (1.804, 46.57)),
        (-5.544, 0.007, None),
        (2.664, 0.322, (1.7205, 34.71)),
        (-3.216, 0.062, (1.8, 29.84)),
        (58.639, d9, None),
        (3.217, 0.353, (1.618, 63.33)),
        (-1.569, 0.057, (1.5673, 42.82)),
        (3.697, d12, None),
        (2.022, 0.157, (1.804, 46.57)),
        (28.437, d14, None),
        (-2.739, 0.05, (1.6477, 33.79)),
        (1.222, 0.102, None),
        (-6.101, 0.106, (1.8044, 39.59)),
        (-1.811, 0.064, None),
        (-0.882, 0.055, (1.7552, 27.51)),
        (1.934, 0.307, (1.6968, 55.53)),
        (-1.348, 0.223, None),
        (16.067, 0.194, (1.8, 29.84)),
        (-2.383, d23, None),
        (2.27, 0.276, (1.497, 81.61)),
        (-3.244, 0.572, None),
        (0.0, 1.035, (1.5163, 64.14)),
        (0.0, d27, None),
    ]


def focal_length(table, epd):
    """F/4 and stop at surface 1 (neither is given)."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 1:
            sm.set_stop()
        if number == 2:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=-0.53673)
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod.efl


out = {}
for position, (focal, *spaces) in POSITIONS.items():
    out[f"f_{position}"] = focal_length(rows(*spaces), focal / 4)
print(json.dumps(out))
