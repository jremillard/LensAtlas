"""US6674582B2/example-9: microscope zoom objective, 20 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # numerical aperture at the object, object distance, d17, d23, d28
    1: (0.025, 157.0436, 0.99158, 29.48771, 7.26951),
    2: (0.02, 157.0436, 3.64313, 19.82495, 14.28073),
    3: (0.0175, 157.0436, 4.96891, 0.49977, 32.28012),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (-0.8448, -3.0742e-05, -1.4891e-09, 0.0, 0.0),
    25: (0.0, -7.5356e-07, -1.9643e-08, 0.0, 0.0),
    28: (0.0, -6.7137e-06, 1.2296e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d17, d23, d28):
    """Radius (0 is flat), thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.848, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d28, None),
        (79.3145, 4.585, 1.497),
        (-54.4167, 2.0, 1.76182),
        (-132.2199, 0.1, None),
        (42.3948, 3.644, 1.56907),  # 10
        (531.983, d23, None),
        (-90.7682, 1.9, 1.74),
        (-10.8034, 1.0, 1.755),
        (11.1509, 1.2366, None),
        (-10.0314, 1.0, 1.67003),  # 15
        (9.8807, 5.0, 1.80518),
        (343.869, d17, None),
        (0.0, 1.5, None),
        (27.3134, 7.834, 1.43875),
        (-8.6521, 1.8, 1.804),  # 20
        (-16.7009, 0.1, None),
        (13.1119, 6.716, 1.43875),
        (-37.0658, 1.5, 1.834),
        (95.4689, 3.828, 1.43875),
        (-35.9588, 0.1, None),  # 25
        (22.1172, 3.414, 1.43875),
        (-583.6711, 0.1, None),
        (15.3749, 3.833, 1.56907),
        (0.0, 0.1, None),
        (9.9879, 6.616, 1.58913),  # 30
        (-9.0446, 3.077, 1.834),
        (9.4339, 1.0976, None),
        (0.0, 0.17, 1.521),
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
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (na, distance, *spaces) in POSITIONS.items():
    out[f"m_{position}"] = abs(float(build(rows(*spaces), na, distance).m))
print(json.dumps(out))
