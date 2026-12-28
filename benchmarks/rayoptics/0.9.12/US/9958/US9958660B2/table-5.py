"""US9958660B2/table-5: microscope relay lens, 14 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d12, d17, d19
    1: (1.0, 61.0335, 4.0804, 15.449, 37.1624),
    2: (1.0, 72.014, 12.124, 10.318, 23.27),
    3: (1.0, 57.654, 48.319, 3.114, 8.638),
}


def rows(d12, d17, d19):
    """Radius (0 is flat), thickness, index."""
    return [
        (94.315, 3.0, 1.755),  # 1
        (29.087, 9.0, 1.59522),
        (-45.693, 1.0, None),
        (50.094, 6.0, 1.59522),
        (-140.417, 3.0, 1.8081),  # 5
        (204.038, d19, None),
        (31.83, 4.0, 1.48749),
        (175.313, d17, None),
        (-283.334, 3.5, 1.70154),
        (-14.478, 1.4, 1.51633),  # 10
        (23.311, 2.199, None),
        (-14.814, 1.4, 1.48749),
        (26.68, d12, None),
        (56.807, 2.5, 1.8),
        (20.622, 6.5, 1.43875),  # 15
        (-27.302, 0.4, None),
        (26.939, 5.5, 1.59522),
        (-72.475, 30.614, None),
        (0.0, 27.5, None),
        (-19.149, 3.8, 1.7725),  # 20
        (-77.152, 6.8, 1.59522),
        (-29.1, 1.0, None),
        (-146.65, 5.2, 1.497),
        (-49.394, -53.089, None),
        (0.0, 0.00411, None),  # 25
    ]


def build(table, epd, distance):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, distance, *spaces) in POSITIONS.items():
    out[f"m_{position}"] = abs(float(build(rows(*spaces), epd, distance).m))
print(json.dumps(out))
