"""US7158315B2/table-16: zoom lens, 17 elements, 71.4 to 294 mm, f/4.05 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d31
    1: (71.4, 4.05, 2.49989, 28.21141, 53.399919),
    2: (135.0, 4.29, 31.01849, 18.59271, 57.308252),
    3: (294.0, 5.7, 43.01129, 2.50011, 87.099764),
}


def rows(d5, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (340.6588, 4.2, (1.51633, 64.14)),  # 1
        (-340.659, 13.43865, None),
        (65.1639, 1.8, (1.784696, 26.3)),
        (45.8381, 8.8, (1.496999, 81.61)),
        (-1308.92, d5, None),  # 5
        (-271.25, 1.4, (1.772499, 49.61)),
        (71.7854, 1.3, None),
        (-566.934, 1.4, (1.772499, 49.61)),
        (24.4437, 4.7, (1.84666, 23.78)),
        (133.0962, 3.75, None),  # 10
        (-46.0918, 1.4, (1.772499, 49.61)),
        (1927.614, d12, None),
        (0.0, 2.0, None),  # 13: stop
        (188.6747, 3.4, (1.639999, 60.09)),
        (-72.245, 0.2, None),  # 15
        (73.7218, 6.0, (1.496999, 81.61)),
        (-38.1983, 1.4, (1.800999, 34.96)),
        (-154.661, 0.2, None),
        (32.255, 4.2, (1.517417, 52.42)),
        (143.854, 7.9, None),  # 20
        (333.5741, 1.3, (1.84666, 23.78)),
        (54.3293, 4.1, (1.48749, 70.24)),
        (-89.5707, 10.2, None),
        (256.9205, 3.6, (1.805181, 25.43)),
        (-35.5686, 1.2, (1.804398, 39.59)),  # 25
        (35.5686, 3.4, None),
        (0.0, 3.1, None),
        (47.0802, 4.0, (1.639799, 34.47)),
        (-96.8946, 2.4, None),
        (-23.3234, 1.2, (1.772499, 49.61)),  # 30
        (-42.5579, d31, None),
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
