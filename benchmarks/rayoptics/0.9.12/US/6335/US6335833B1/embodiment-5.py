"""US6335833B1/embodiment-5: microscope zoom lens, 14 elements, 63 to 828 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d5, d10, d15
    1: (3.1425, 1.3, 97.462, 2.45),
    2: (10.753, 25.846, 52.794, 22.572),
    3: (41.404, 38.312, 3.236, 59.664),
}


def rows(d5, d10, d15):
    """Radius (0 is flat), thickness, index."""
    return [
        (76.638, 3.1, 1.51633),  # 1
        (-49.553, 1.86, 1.801),
        (-306.191, 0.3, None),
        (107.447, 2.15, 1.497),
        (-107.447, d5, None),  # 5
        (-108.043, 1.84, 1.6779),
        (15.223, 3.76, 1.80518),
        (37.579, 4.4577, None),
        (-97.253, 1.75, 1.72916),
        (48.029, d10, None),  # 10
        (92.536, 2.4, 1.80518),
        (40.598, 2.6, 1.497),
        (-130.354, 0.25, None),
        (66.759, 2.36, 1.58913),
        (-100.135, d15, None),  # 15
        (-169.747, 2.2, 1.6779),
        (29.398, 2.76, 1.72151),
        (69.345, 5.0, None),
        (40.647, 3.0, 1.52249),
        (190.448, 2.097, None),  # 20
        (35.524, 3.5, 1.48749),
        (0.0, 2.0, 1.57099),
        (26.819, 27.0, None),
        (0.0, 100.0, 1.51633),
        (0.0, 28.5, None),  # 25
        (0.0, 65.0, 1.56883),
        (0.0, 19.6031, None),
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
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    out[f"f_{position}"] = float(build(rows(*spaces), epd).fl_obj)
print(json.dumps(out))
