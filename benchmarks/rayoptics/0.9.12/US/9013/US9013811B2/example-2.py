"""US9013811B2/example-2: miniature camera lens, 4 elements, 6.618 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.618 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.2857, 1.972, (1.48749, 70.23)),  # 1
    (2.7714, 1.001, None),
    (0.0, 2.372, None),  # 3: stop
    (6.0035, 1.944, (1.7725, 49.6)),
    (-12.3259, 0.756, None),  # 5
    (46.845, 0.6, (1.6336, 23.59)),
    (3.8759, 0.269, None),
    (5.5625, 1.803, (1.53391, 55.96)),
    (-7.3751, 6.657, None),
    (0.0, 0.5, (1.5168, 64.2)),  # 10
    (0.0, 0.5, None),
    (0.0, 0.0, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    4: (-0.7803220359, 9.290544304e-05, 5.440577575e-05, 2.907105884e-05, 1.786103479e-05, 1.44051026e-05, -2.94729361e-07, -3.561012953e-06, 8.00636984e-07),
    5: (0.361211787, -3.678886793e-04, -1.504353683e-04, -7.063452769e-05, -2.606767329e-05, -5.513357923e-06, 3.198433831e-06, 5.204776477e-06, -1.712187847e-06),
    6: (6.644015446, 3.239453605e-03, -2.475272182e-03, -4.988083981e-05, -6.229346414e-04, -4.864392569e-04, 3.906081366e-05, 3.344460658e-04, -9.879670687e-05),
    7: (-1.016787447, 1.769018421e-02, 3.105698654e-03, -3.073348234e-03, -1.729071335e-03, -1.166062041e-03, 2.681106833e-04, 6.374428212e-04, -1.88783249e-04),
    8: (-4.476505607, 2.022626983e-02, 5.177164279e-03, -4.399676764e-04, -1.581158893e-03, -1.27551646e-04, -6.950005501e-04, 6.883862747e-04, -1.419354128e-04),
    9: (-6.627672447, 4.518156438e-03, 7.67952107e-04, -5.128820438e-04, 4.546865685e-04, 2.291539248e-04, -9.480460588e-05, -1.81438364e-07, 4.938157125e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(lens).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
