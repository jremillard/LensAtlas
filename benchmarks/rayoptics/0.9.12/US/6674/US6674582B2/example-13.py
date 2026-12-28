"""US6674582B2/example-13: microscope zoom objective, 22 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d13, d18, d23, d29
    1: (1.0, 157.037, 0.3, 13.14247, 5.38548, 19.20194),
    2: (1.0, 157.037, 8.99223, 9.1427, 1.06496, 18.83),
    3: (1.0, 157.037, 12.8866, 0.5094, 0.1, 24.53389),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.0047, 9.7014e-07, 2.9352e-09, 1.0273e-13, 6.5452e-13),
    26: (0.1287, -0.0002067, -1.2544e-06, -9.4915e-09, -1.8356e-11),
    29: (-0.0009, 3.852e-05, -2.2226e-06, 1.9103e-08, -8.8322e-11),
}  # fmt: skip


def rows(d13, d18, d23, d29):
    """Radius (0 is flat), thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.848, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d29, None),
        (-71.2871, 2.5581, 1.80518),
        (-8.9353, 1.5, 1.51633),
        (14.6275, 3.7145, None),
        (-5.4561, 2.7756, 1.7552),  # 10
        (-257.9154, 6.6402, 1.804),
        (-11.0963, d23, None),
        (28.1402, 2.0, 1.7847),
        (15.948, 4.8003, 1.43875),
        (-37.1991, 0.1, None),  # 15
        (18.9119, 2.8978, 1.56907),
        (141.788, d18, None),
        (204.8764, 2.0633, 1.80518),
        (-10.3434, 1.0, 1.755),
        (12.1308, 1.3752, None),  # 20
        (-11.1272, 1.0, 1.7725),
        (-300.7783, d13, None),
        (12.2202, 7.0227, 1.43875),
        (-9.1408, 1.8, 1.834),
        (-26.2489, 0.1, None),  # 25
        (10.9826, 4.6226, 1.497),
        (-28.3148, 1.8, 1.755),
        (55.3616, 3.8931, 1.497),
        (-17.302, 0.1, None),
        (8.6944, 3.9419, 1.56907),  # 30
        (72.121, 0.1, None),
        (6.6576, 3.7347, 1.618),
        (-11.1876, 1.4437, 1.834),
        (5.3778, 0.8165, None),
        (0.0, 0.17, 1.521),  # 35
        (0.0, 0.0, None),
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
for position, (epd, distance, *spaces) in POSITIONS.items():
    out[f"m_{position}"] = abs(float(build(rows(*spaces), epd, distance).m))
print(json.dumps(out))
