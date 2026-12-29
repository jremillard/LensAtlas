"""US6674582B2/example-10: microscope zoom objective, 20 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # numerical aperture at the object, object distance, d17, d23, d28
    1: (0.025, 157.0436, 2.90471, 13.81621, 30.47728),
    2: (0.02, 157.0436, 7.02218, 9.39132, 30.7847),
    3: (0.01625, 157.0436, 9.08107, 0.54182, 37.57531),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (-0.0639, -6.3528e-05, -2.5357e-07, -1.0715e-09, 0.0),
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
        (36.9985, 3.765, 1.497),
        (-37.3998, 1.95, 1.76182),
        (-109.3114, 0.1, None),
        (22.7327, 2.965, 1.497),  # 10
        (578.072, d23, None),
        (0.0, 1.9816, 1.74),
        (-14.0731, 0.99, 1.72916),
        (9.3583, 1.0237, None),
        (-8.7512, 0.937, 1.67003),  # 15
        (7.829, 1.56, 1.80518),
        (39.6951, d17, None),
        (0.0, 2.7635, None),
        (56.7416, 5.985, 1.43875),
        (-8.0689, 1.66, 1.804),  # 20
        (-17.5164, 0.1, None),
        (22.8474, 5.3, 1.43875),
        (-26.2537, 0.1, None),
        (16.0632, 4.94, 1.497),
        (-31.338, 0.1, None),  # 25
        (13.8083, 4.62, 1.43875),
        (-19.9591, 1.642, 1.741),
        (7.0306, 5.093, 1.497),
        (-12.8957, 0.4471, None),
        (4.9396, 2.3777, 1.48749),  # 30
        (-253.4277, 1.02, 1.7847),
        (4.9361, 1.2112, None),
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
