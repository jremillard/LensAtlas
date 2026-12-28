"""US7158315B2/table-14: zoom lens, 17 elements, 71.4 to 294 mm, f/4.07 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, d5, d12, d30
    1: (71.4, 4.07, 2.00494, 29.7003, 51.850967),
    2: (134.91, 4.21, 36.17786, 19.40726, 54.134451),
    3: (294.0, 5.8, 49.70524, 2.0, 80.850842),
}


def rows(d5, d12, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (469.3093, 3.4317, (1.51633, 64.14)),  # 1
        (-469.3093, 15.5565, None),
        (70.6717, 2.5, (1.761821, 26.52)),
        (47.9817, 8.6474, (1.48749, 70.23)),
        (-513.7728, d5, None),  # 5
        (-449.1622, 1.4, (1.772499, 49.6)),
        (121.4673, 1.3256, None),
        (-170.8246, 1.4, (1.772499, 49.6)),
        (25.7253, 4.1467, (1.84666, 23.78)),
        (114.2679, 2.1893, None),  # 10
        (-58.0505, 1.4, (1.772499, 49.6)),
        (427.6062, d12, None),
        (184.6338, 3.0978, (1.740999, 52.64)),
        (-77.4294, 0.2, None),
        (60.532, 6.2886, (1.496999, 81.54)),  # 15
        (-38.0057, 1.4, (1.800999, 34.97)),
        (-2769.6388, 0.2, None),
        (29.4015, 3.3326, (1.603112, 60.64)),
        (65.7395, 7.2941, None),
        (48.4532, 1.3, (1.84666, 23.78)),  # 20
        (28.7258, 4.3311, (1.48749, 70.23)),
        (-116.3213, 1.4, None),
        (0.0, 3.6, None),  # 23: stop
        (192.124, 2.6534, (1.805181, 25.42)),
        (-39.8609, 1.2, (1.804398, 39.58)),  # 25
        (36.5, 8.1971, None),
        (74.0134, 3.9109, (1.688931, 31.07)),
        (-49.3643, 1.8413, None),
        (-22.3167, 1.2, (1.772499, 49.6)),
        (-89.5841, d30, None),  # 30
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
