# Ultra wide-angle camera lens, 8 elements, 1.36 mm

- lens: US12717151B2/embodiment-5
- source: US12717151B2
- example: Embodiment 5, second optical system, in text.md
- type: ultra wide-angle camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.36
- f_number: not given
- half_field_deg: 107
- wavelength_um: 0.5876
- reading: AI

## Description

A ultra wide-angle camera lens by Zhejiang Sunny Optics from the patent "Virtual reality apparatus".
It has 8 elements and 14 aspheric surfaces. The focal length is 1.36 mm, with a half field of 107
degrees. It is the camera of a headset and looks at the surroundings.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4750 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter 1.23.
- Half field: 107 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.3946 | 0.494 | 1.62 / 60.2 | element 1 |
| 2 | 2.8771 | 2.0195 | air |  |
| 3 | -15.4392 | 0.2907 | 1.54 / 56.11 | element 2, asphere |
| 4 | 1.5771 | 0.1374 | air | asphere |
| 5 | 2.8117 | 0.6605 | 1.67 / 19.24 | element 3, asphere |
| 6 | 9.4329 | 0.8875 | air | asphere |
| 7 | infinity | 0.135 | air | stop |
| 8 | -21.7683 | 1.3167 | 1.54 / 56.11 | element 4, asphere |
| 9 | -2.2178 | 0.1024 | air | asphere |
| 10 | 4.5882 | 1.744 | 1.69 / 53.15 | element 5, asphere |
| 11 | -5.9856 | 0.1048 | air | asphere |
| 12 | -1.8262 | 0.2676 | 1.67 / 19.24 | element 6, asphere |
| 13 | 93.3034 | 0.0428 | air | asphere |
| 14 | 3.2466 | 1.0384 | 1.54 / 56.11 | element 7, asphere |
| 15 | -12.8683 | 0.0442 | air | asphere |
| 16 | 1.4963 | 0.9391 | 1.54 / 56.11 | element 8, asphere |
| 17 | 2.85 | 0.7005 | air | asphere |
| 18 | infinity | 0.1995 | 1.52 / 64.17 | plane plate |
| 19 | infinity | 0.4655 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 8.2487 | -2.4211E-02 | 5.0252E-02 | -5.9057E-02 | 4.9973E-02 | -3.0256E-02 | 1.3223E-02 | -4.2181E-03 | 9.8791E-04 | -1.6951E-04 | 2.1039E-05 | -1.8368E-06 | 1.0692E-07 | -3.7231E-09 | 5.8631E-11 |
| 4 | -0.1717 | -1.4831E-01 | 9.4853E-01 | -5.3778E+00 | 1.9578E+01 | -4.7592E+01 | 7.9956E+01 | -9.5079E+01 | 8.1124E+01 | -4.9805E+01 | 2.1799E+01 | -6.6324E+00 | 1.3323E+00 | -1.5882E-01 | 8.5043E-03 |
| 5 | 1.6382 | -1.4839E-02 | 2.7449E-01 | -1.8908E+00 | 7.8802E+00 | -2.1345E+01 | 3.933E+01 | -5.0721E+01 | 4.655E+01 | -3.0552E+01 | 1.423E+01 | -4.5914E+00 | 9.7559E-01 | -1.2277E-01 | 6.9296E-03 |
| 6 | 55.2207 | 1.0859E-01 | -9.4767E-01 | 8.2905E+00 | -4.4727E+01 | 1.6079E+02 | -4.0136E+02 | 7.1369E+02 | -9.1615E+02 | 8.5091E+02 | -5.6627E+02 | 2.6315E+02 | -8.107E+01 | 1.4874E+01 | -1.2299E+00 |
| 8 | -65.8328 | 1.2733E-02 | -9.4588E-02 | 3.0322E-01 | -5.1061E-01 | 3.0032E-01 | 4.7651E-01 | -1.2213E+00 | 1.2736E+00 | -7.6831E-01 | 2.7812E-01 | -5.6267E-02 | 4.906E-03 | 0 | 0 |
| 9 | 0.1181 | -2.4923E-02 | 8.8028E-02 | -2.1408E-01 | 3.4821E-01 | -3.7615E-01 | 2.7387E-01 | -1.3476E-01 | 4.4088E-02 | -9.1678E-03 | 1.0942E-03 | -5.6933E-05 | 0 | 0 | 0 |
| 10 | 0.6009 | -2.3218E-02 | 4.9214E-02 | -9.7535E-02 | 1.3547E-01 | -1.3054E-01 | 8.9624E-02 | -4.4545E-02 | 1.6101E-02 | -4.2041E-03 | 7.7725E-04 | -9.7817E-05 | 7.7853E-06 | -3.3755E-07 | 5.3948E-09 |
| 11 | -0.0342 | -3.6133E-02 | -8.0611E-02 | 3.6486E-01 | -6.1972E-01 | 5.4282E-01 | -2.2427E-01 | -1.4517E-02 | 6.9591E-02 | -4.0629E-02 | 1.3106E-02 | -2.6489E-03 | 3.3504E-04 | -2.4392E-05 | 7.8351E-07 |
| 12 | -1.0163 | 3.3061E-02 | 1.01E-01 | -5.5083E-02 | -1.1388E-01 | 1.3545E-01 | 5.4053E-03 | -1.0476E-01 | 9.2896E-02 | -4.3757E-02 | 1.2946E-02 | -2.4906E-03 | 3.0429E-04 | -2.1546E-05 | 6.7552E-07 |
| 13 | 99.9 | -7.854E-03 | 1.2887E-01 | -2.0726E-01 | 2.0015E-01 | -1.216E-01 | 3.8183E-02 | 4.2254E-03 | -1.0946E-02 | 5.8194E-03 | -1.7805E-03 | 3.4726E-04 | -4.2745E-05 | 3.0388E-06 | -9.5342E-08 |
| 14 | 0.2044 | -5.5177E-03 | -1.0108E-01 | 1.8121E-01 | -2.1013E-01 | 1.7968E-01 | -1.1503E-01 | 5.4887E-02 | -1.9266E-02 | 4.8799E-03 | -8.6606E-04 | 1.0252E-04 | -7.3801E-06 | 2.6232E-07 | -2.0857E-09 |
| 15 | -6.8177 | 1.2009E-01 | -4.5536E-01 | 7.8084E-01 | -9.1718E-01 | 7.8769E-01 | -5.0269E-01 | 2.3965E-01 | -8.527E-02 | 2.2474E-02 | -4.3144E-03 | 5.8495E-04 | -5.2961E-05 | 2.8682E-06 | -7.0165E-08 |
| 16 | -1.3249 | 5.4664E-02 | -2.7678E-01 | 4.1408E-01 | -4.0248E-01 | 2.7451E-01 | -1.3485E-01 | 4.8394E-02 | -1.2759E-02 | 2.4634E-03 | -3.4357E-04 | 3.3635E-05 | -2.1891E-06 | 8.4924E-08 | -1.4839E-09 |
| 17 | -0.2557 | 5.3236E-02 | -8.7062E-02 | 7.4872E-02 | -6.1154E-02 | 4.3466E-02 | -2.3557E-02 | 9.2943E-03 | -2.6456E-03 | 5.4112E-04 | -7.8648E-05 | 7.9158E-06 | -5.2393E-07 | 2.0493E-08 | -3.586E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.36 | mm | 0.03 | printed | Table 16 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 4750 mm | 0.4655 | mm | 0.05 | printed | Table 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal lengths of all eight elements in Table 16; the ones from this table
  agree within about 1 percent. The indices have only two decimals and seem to be cut off, not
  rounded (the same plastic is 1.546 elsewhere in the patent and 1.54 here). That makes the focal
  length about 1 percent longer than printed and moves the image by 0.03 to 0.04 mm.
- The first optical systems of the patent (Embodiments 1 to 4, folded headset eyepieces) are not in
  LensAtlas: their aspheric terms are given for a scaled height, and the text does not say the
  scale.
- The table is sharp to about 75 degrees off the axis. Rays from further out miss or blur,
  although the patent prints a field of 214 degrees. The aspheres of surfaces 4 to 6 and 8 have
  terms up to the power of 30 that cancel each other. They are printed with five digits, and the
  surface turns over just outside the used part.
- The table was read by an AI from the text of the patent and traced before it was taken.
