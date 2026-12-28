"""US4666256A/embodiment-2: microscope objective, 12 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d7, d11
    1: (1.4, 0.3978, 1.2143),
    2: (1.4, 0.9487, 0.66342),
    3: (1.4, 1.3036, 0.3085),
}


def rows(d7, d11):
    """Radius (0 is flat), thickness, index."""
    return [
        (1.6587, 0.8583, 1.6165),  # 1
        (-1.1462, 0.2552, 1.61266),
        (0.8604, 1.5774, None),
        (-1.8223, 0.6263, 1.49782),
        (-1.32, 0.1508, 1.74),  # 5
        (-6.2412, 0.5915, 1.49782),
        (-1.4498, d11, None),
        (9.2691, 0.232, 1.6968),
        (1.9434, 1.2062, 1.43388),
        (-1.8096, 0.1738, 1.6968),  # 10
        (-4.2865, d7, None),
        (4.7993, 1.183, 1.43388),
        (-2.2501, 0.3364, 1.7552),
        (-3.2217, 0.232, None),
        (2.8114, 0.4639, 1.49782),  # 15
        (-45.7324, 0.0463, None),
        (1.2772, 0.6379, 1.6516),
        (1.914, 1.10895, None),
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
    if position == 2:  # the only setting with a printed focal length
        out[f"f_{position}"] = float(build(rows(*spaces), epd).fl_obj)
print(json.dumps(out))
