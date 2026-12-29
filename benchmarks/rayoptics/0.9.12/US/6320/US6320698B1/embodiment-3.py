"""US6320698B1/embodiment-3: zoom lens, 15 elements, 36 to 68.5 mm, f/2.85 to 2.86. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, d8, d16, s16, d21, d27
    1: (36, 2.85, 35.90188, 5.57243, 3.57243, 17.7571, 37.8905),
    2: (68.5, 2.86, 2.80378, 16.43503, 14.43503, 6.7945, 48.7527),
}


def rows(d8, d16, s16, d21, d27):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (149.4295, 3.0, (1.80458, 25.5)),  # 1
        (398.3922, 0.2, None),
        (214.5071, 2.1, (1.67025, 57.53)),
        (39.0567, 7.7, None),
        (-720.3689, 2.0, (1.67025, 57.53)),  # 5
        (42.9937, 3.1, None),
        (42.4532, 3.5, (1.86074, 23.01)),
        (65.3028, d8, None),
        (44.0854, 1.4, (1.86074, 23.01)),
        (27.129, 9.0, (1.48749, 70.41)),  # 10
        (-70.466, 1.4, (1.80458, 25.5)),
        (-113.6333, 0.1, None),
        (56.671, 5.8, (1.48749, 70.41)),
        (-77.8313, 0.1, None),
        (34.8137, 3.6, (1.51835, 60.23)),  # 15
        (71.4894, s16, None),
        (0.0, d16 - s16, None),  # 17: stop
        (-60.8388, 2.4, (1.86074, 23.01)),
        (-32.421, 1.1, (1.5186, 69.98)),
        (680.4752, 1.3, None),  # 20
        (-111.6932, 1.4, (1.5186, 69.98)),
        (40.4027, d21, None),
        (-64.1884, 5.0, (1.58913, 61.09)),
        (-29.0449, 0.1, None),
        (56.9417, 5.0, (1.62041, 60.14)),  # 25
        (-64.3742, 2.3, None),
        (-32.8044, 1.4, (1.80458, 25.5)),
        (-142.6489, d27, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
