"""US6674582B2/example-6: microscope zoom objective, 21 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # numerical aperture at the object, object distance, d19, d25, d30
    1: (0.025, 157.0375, 0.99814, 15.19042, 82.13944),
    2: (0.02, 157.0375, 28.9972, 10.29361, 59.03719),
    3: (0.015, 157.0375, 42.9967, 0.5, 54.8313),
}


def rows(d19, d25, d30):
    """Radius (0 is flat), thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.8477, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d30, None),
        (-54.4101, 2.0, 1.7185),
        (27.5562, 4.7111, 1.48749),
        (-33.9989, 0.1, None),
        (29.0219, 3.2007, 1.755),  # 10
        (-1064.6111, d25, None),
        (20.2064, 3.3224, 1.80518),
        (-18.5149, 1.0014, 1.51633),
        (10.8896, 2.2337, None),
        (-11.4964, 3.2235, 1.741),  # 15
        (-6.5094, 1.0, 1.68893),
        (27.3478, d19, None),
        (0.0, 1.5, None),
        (93.4836, 2.0653, 1.48749),
        (-50.4649, 0.5113, None),  # 20
        (27.9432, 3.9865, 1.497),
        (-9.2471, 1.5, 1.755),
        (-128.1662, 0.1914, None),
        (17.2294, 3.0422, 1.497),
        (-26.49, 1.5, 1.6445),  # 25
        (148.9692, 0.4885, None),
        (12.4231, 4.6385, 1.497),
        (-11.7194, 3.6946, 1.8061),
        (-19.1898, 0.1, None),
        (8.2813, 2.3508, 1.755),  # 30
        (36.1528, 0.1, None),
        (9.2642, 2.8008, 1.48749),
        (-9.3364, 1.0, 1.8061),
        (7.2882, 1.2393, None),
        (0.0, 0.17, 1.521),  # 35
        (0.0, 0.0, None),
    ]


def build(table, na, distance):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "NA"], value=na)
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
for position, (na, distance, *spaces) in POSITIONS.items():
    out[f"m_{position}"] = abs(float(build(rows(*spaces), na, distance).m))
print(json.dumps(out))
