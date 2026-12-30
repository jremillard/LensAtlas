"""Miniature camera lens, 5 elements, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30, A32
    1: (-0.079531, 9.0513e-05, 0.0089226, -0.024575, 0.039735, -0.029796, 0.00078415, 0.010194, -0.0013002, -0.0020621, -0.00089055, 0.00052631, 0.00047768, 3.8524e-05, -0.00025726, 6.992e-05),
    2: (-235.06, -0.068546, 0.094112, -0.01838, -0.072924, 0.029466, 0.077128, -0.049418, -0.043872, 0.018679, 0.038529, -0.017096, -0.0077899, -0.00105, 0.005523, -0.0015799),
    3: (-81.761, -0.10178, 0.16117, -0.054052, -0.089324, 0.05408, 0.076034, -0.017098, -0.094721, 0.013421, 0.053037, 0.0059623, 0.0041403, -0.061138, 0.047036, -0.01049),
    4: (-7.6166, -0.014563, 0.016487, 0.23197, -0.64, 0.8293, -0.5124, 0.12011, -0.047633, 0.0090434, 0.09118, -0.010895, -0.063306, -0.019589, 0.057954, -0.018867),
    5: (-1686100.0, -0.043922, -0.062287, 0.15561, -0.20557, 0.034774, 0.15187, -0.0285, -0.1238, -0.014828, 0.055756, 0.11655, -0.066829, -0.12488, 0.12624, -0.032692),
    6: (155.56, -0.050074, -0.0086186, 0.0035054, -0.01684, 0.020234, -0.0075091, -0.0015326, 4.5731e-05, 0.001563, -0.00023889, -0.0001644, -0.00010934, 3.9645e-05, 3.3676e-05, -1.1081e-05),
    7: (-4.3558, -0.015761, -0.059246, 0.067134, -0.052408, 0.014044, 0.0035332, -0.0011288, -0.00050864, 2.1334e-05, 4.8304e-05, 9.426e-06, -2.0999e-06, -1.251e-06, 8.327e-08, 3.3846e-08),
    8: (0.0, -0.017939, -0.055235, 0.12873, -0.13059, 0.072262, -0.022814, 0.0041227, -0.00039855, 1.6034e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -0.30428, 0.15389, -0.064088, 0.02185, -0.0051369, 0.00077292, -7.1105e-05, 3.6518e-06, -8.0418e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, -0.29372, 0.15709, -0.059673, 0.015185, -0.0025539, 0.00027897, -1.9004e-05, 7.3344e-07, -1.2253e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.956, 0.92, 1.5444),  # 1
    (8.46, 0.055, None),
    (6.964, 0.314, 1.67),
    (3.643, 0.393, None),
    (175.64, 0.739, 1.5444),  # 5
    (-18.498, 0.409, None),
    (-17.471, 0.913, 1.5444),
    (-2.952, 0.486, None),
    (3.762, 0.54, 1.5346),
    (1.316, 0.446, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.505, None),  # 12
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
