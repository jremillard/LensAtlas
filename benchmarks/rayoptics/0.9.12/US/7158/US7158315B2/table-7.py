"""US7158315B2/table-7: zoom lens, 17 elements, 71.4 to 294 mm, f/3.99 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d20, d31
    1: (71.4, 3.99, 4.03725, 34.46408, 23.89184, 40.000189),
    2: (134.9, 4.52, 36.57205, 20.96534, 23.91724, 50.654798),
    3: (294.0, 5.75, 57.18679, 1.0, 24.20639, 75.000081),
}


def rows(d5, d12, d20, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (92.3146, 1.8, (1.800999, 34.97)),  # 1
        (60.1527, 9.0323, (1.496999, 81.54)),
        (-249.0431, 0.2, None),
        (80.8726, 2.776, (1.48749, 70.23)),
        (103.7057, d5, None),  # 5
        (67.7254, 1.4, (1.72825, 28.46)),
        (34.142, 4.4733, None),
        (-56.4538, 1.4, (1.620411, 60.29)),
        (40.9332, 3.9004, (1.84666, 23.78)),
        (-339.3969, 1.7837, None),  # 10
        (-50.6122, 1.4, (1.733997, 51.47)),
        (-623.8156, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (102.7196, 3.8033, (1.639999, 60.08)),
        (-83.7403, 0.2, None),  # 15
        (51.782, 5.2043, (1.496999, 81.54)),
        (-63.2478, 1.4, (1.800999, 34.97)),
        (327.7985, 0.2, None),
        (41.615, 3.5656, (1.804, 46.57)),
        (67.498, d20, None),  # 20
        (65.4401, 1.4, (1.84666, 23.78)),
        (20.9137, 3.9266, (1.48749, 70.23)),
        (-450.5603, 4.1017, None),
        (167.106, 3.8379, (1.72825, 28.46)),
        (-25.2899, 0.2, None),  # 25
        (-25.2945, 1.4, (1.806098, 40.92)),
        (36.0693, 4.0874, None),
        (32.4764, 4.5076, (1.698947, 30.13)),
        (-134.5935, 4.2066, None),
        (-31.0368, 1.4, (1.639999, 60.08)),  # 30
        (-108.8255, d31, None),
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
